"""LLM stages: (1) analyse a regulation against its enabling provisions, (2) adversarially verify.

Both stages use structured outputs (JSON schema), adaptive thinking and a frozen, cached system
prompt. `run_live` streams one request at a time; `submit_batch` / `collect_batch` use the Message
Batches API (half price, asynchronous) for full-corpus runs.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

try:  # only the live/batch API calls need the SDK; session batches (sklegal.batches) do not
    import anthropic
except ImportError:  # pragma: no cover
    anthropic = None

DEFAULT_MODEL = "claude-opus-5-5"
MAX_BODY_CHARS = 600_000
FALLBACK_BETA = "server-side-fallback-2026-07-01"

GAP_TYPES = [
    "NO_STATUTORY_BASIS", "EXCEEDS_DELEGATED_SCOPE", "WRONG_ISSUER", "CONTRA_LEGEM",
    "OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW", "CITED_BASIS_NONEXISTENT", "MISCITED_BASIS",
    "BASIS_LATER_REPEALED", "OTHER",
]

LEGAL_FRAME = """\
# Legal frame (Slovak Republic)

* Art. 120(1) Constitution: the Government may issue regulations (nariadenia vlády) "to implement a statute".
  No specific delegation is required, but the regulation must implement a statute and stay within it
  (secundum et intra legem). Art. 120(2) with Act No. 19/2002 Coll. allows approximation regulations
  transposing EU law within the limits that act sets.
* Art. 123 Constitution: ministries and other central state administration bodies may issue generally
  binding legal regulations (vyhláška, výnos) "on the basis and within the limits of statutes, if they
  are empowered to do so by statute". A decree therefore needs an express statutory delegation,
  addressed to that issuer, whose subject matter covers each provision.
* Art. 13(1)(a): obligations may be imposed only by statute or on the basis of a statute, within its
  limits. Art. 13(2): limits on fundamental rights may be set only by statute.
* The opening formula ("… podľa § X zákona č. … ustanovuje:") comes from the Government Legislative
  Rules. Unlike Art. 80(1) sentence 3 of the German Basic Law, the Slovak Constitution has no express
  duty to cite. A provision covered by a valid but uncited delegation is most likely only a formal
  defect. What matters most is whether any valid delegation covers it.
* Review is concentrated in the Constitutional Court (Art. 125(1)(b), Art. 125(3): non-conforming
  provisions lose effect; Art. 130: standing; Art. 144(2): courts refer). A defective provision is not
  void automatically. Practical consequences must be framed accordingly: who could raise it, in what
  proceedings, and with what likely outcome.

# Gap types

NO_STATUTORY_BASIS: no supplied delegation (and none you can identify with confidence) covers the provision.
EXCEEDS_DELEGATED_SCOPE: a delegation exists, but the provision regulates beyond its subject matter or limits.
WRONG_ISSUER: the delegation empowers a different body (e.g. the Government, another ministry).
CONTRA_LEGEM: the provision contradicts the statute it implements.
OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW: imposes duties on persons, or limits rights, without statutory basis.
CITED_BASIS_NONEXISTENT: the cited provision did not exist (in the versions supplied) when the regulation
  was issued or took effect.
MISCITED_BASIS: the provision is covered only by a delegation that is not cited (formal defect).
BASIS_LATER_REPEALED: the regulation is still in force but its enabling provision no longer exists.
OTHER: something else a public-law specialist should look at.
"""

ANALYST_SYSTEM = f"""\
You are a specialist in Slovak constitutional and administrative law. You are reviewing one piece of
Slovak secondary legislation for gaps in its statutory authority. The work replicates, for Slovakia,
the study in which Ringe & Folkerts found German regulations whose provisions were not covered by the
enabling provision they cited (e.g. an amendment adding a confidentiality rule while citing only an
enabling clause about the list of occupational diseases).

{LEGAL_FRAME}

# What you receive

The regulation's metadata and opening formula; for each provision it cites, the text of that
provision and of its enclosing section, taken from the consolidated version(s) of the act in force
when the regulation was issued and when it took effect; every other enabling clause found in those
acts; the results of automatic checks; and the full text of the regulation. Long tables may be
shortened; such places are marked.

# How to work

1. For each cited provision, decide whether it is a valid delegation, to whom it is addressed, and
   what subject matter it delegates.
2. Go through the regulation provision by provision. For an amending regulation, go point by point
   (Čl. I bod 1, 2, …). For each normative provision, ask whether a cited delegation covers it. If
   none does, check the other enabling clauses supplied.
3. Do not flag: entry-into-force and repeal clauses; transposition annexes listing EU acts;
   provisions that only restate the statute; definitions used purely within the regulation (unless
   they change the meaning of statutory terms); technical detail clearly within a "podrobnosti"
   delegation.
4. Read delegations as a Slovak court would. "Podrobnosti o X" covers the details of X, not new
   rights, duties or subject matter outside X. Delegations are not read narrowly for drafting
   convenience, but they are not read as open-ended either.
5. Precision matters far more than recall. Most regulations have no gap; then return an empty
   `findings` list. Flag only what you could defend to a sceptical constitutional lawyer, and quote
   the exact words on which the finding turns, from both the regulation and the delegation.
6. If the material supplied is not enough to decide (e.g. the delegation lies in an act that was not
   supplied), say so in `limitations`. Do not guess.
7. `practical_consequence` must be realistic for Slovakia: who is affected, who could raise the
   defect and how (court referral under Art. 144(2), petition under Art. 130), and what would
   follow. Rate `harm_potential` as the harm that could result if someone exploited the gap before
   it was fixed (health, safety, public finances, criminal enforcement → high).

Write explanations in English; keep quotations in Slovak.
"""

VERIFIER_SYSTEM = f"""\
You are the sceptical second reviewer in a study screening Slovak secondary legislation for gaps in
statutory authority. A first reviewer produced candidate findings. For each one, do your utmost to
defend the regulation, as counsel for the issuing ministry and then as a Constitutional Court
rapporteur weighing both sides:

* Is the provision in fact covered by a cited delegation, read as a Slovak court would read it?
* Is it covered by another delegation supplied (then at most MISCITED_BASIS), by Art. 120(1)
  (government regulations), by directly applicable EU law, or by a statute that plainly exists but
  was not supplied?
* Is the provision non-normative (restating the statute, internal definition, transitional,
  technical)?
* Is the gap an artefact of the data: wrong version of the act, a provision renumbered, a range of
  letters ("písm. e) až h)") only partly shown, a table that was shortened?
* Is the practical consequence stated correctly for Slovak law (no automatic nullity)?

{LEGAL_FRAME}

Verdicts: CONFIRMED (the gap survives your best defence), WEAKENED (a credible defence exists but the
point is arguable; keep for human review), REBUTTED (the defence succeeds or the finding is an
artefact). Be strict: REBUTTED is the correct verdict for most weak findings. List concretely what a
human expert must check before the finding could be published.

Write in English; keep quotations in Slovak.
"""

_STR = {"type": "string"}
_LEVEL = {"type": "string", "enum": ["low", "medium", "high"]}


def _obj(props: dict) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


ANALYSIS_SCHEMA = _obj({
    "regulation_summary": _STR,
    "basis_assessment": {"type": "array", "items": _obj({
        "citation": _STR,
        "is_valid_delegation": {"type": "boolean"},
        "addressee": _STR,
        "addressee_matches_issuer": {"type": "boolean"},
        "delegated_subject_matter": _STR,
        "notes": _STR,
    })},
    "findings": {"type": "array", "items": _obj({
        "provision": _STR,
        "regulation_quote": _STR,
        "gap_type": {"type": "string", "enum": GAP_TYPES},
        "closest_delegation": _STR,
        "delegation_quote": _STR,
        "uncited_basis_that_would_cover_it": _STR,
        "explanation": _STR,
        "practical_consequence": _STR,
        "harm_potential": _LEVEL,
        "confidence": _LEVEL,
    })},
    "limitations": _STR,
})

VERIFY_SCHEMA = _obj({
    "verdicts": {"type": "array", "items": _obj({
        "finding_index": {"type": "integer"},
        "verdict": {"type": "string", "enum": ["CONFIRMED", "WEAKENED", "REBUTTED"]},
        "strongest_defence": _STR,
        "revised_gap_type": {"type": "string", "enum": GAP_TYPES},
        "revised_practical_consequence": _STR,
        "human_checks": {"type": "array", "items": _STR},
    })},
})

RECHECKER_SYSTEM = VERIFIER_SYSTEM + """
# This is a re-check

The first analysis of this regulation saw an incomplete text: the parser had dropped parts of the
regulation or of the cited acts. The prompt now carries the repaired text. The earlier findings are
listed without any earlier verdict; judge each one afresh on the full material, as above.

Then look for gaps the first reviewer could have missed because text was missing, and report them in
`new_findings` (the same standard: precision over recall, usually an empty list). Do not repeat an
earlier finding there. Say in `limitations` what the material still cannot settle.
"""

RECHECK_SCHEMA = _obj({
    "verdicts": VERIFY_SCHEMA["properties"]["verdicts"],
    "new_findings": ANALYSIS_SCHEMA["properties"]["findings"],
    "limitations": _STR,
})


# --------------------------------------------------------------------------------------
# Rendering a record as model input
# --------------------------------------------------------------------------------------

def render_record(r: dict, lint_flags: list[dict] | None = None) -> str:
    reg = r["regulation"]
    out = [
        "<regulation>",
        f"id: {r['id']} Z. z.",
        f"type: {reg['kind_label']} ({r['kind']}){' — AMENDING REGULATION' if r['is_amendment'] else ''}",
        f"issuer: {reg['issuer']}",
        f"issued: {reg['issued_on']} ({reg['date_text']})",
        f"effective from: {r['effective_from']}",
        f"still in force: {r['in_force']}" + (f" (repealed by {', '.join(r['repealed_by'])})" if r["repealed_by"] else ""),
        f"title: {reg['title']}",
        f"opening formula: {reg['preamble']}",
        "</regulation>",
        "",
    ]
    tv = r.get("text_version")
    if tv:
        out += ["<text_version>",
                f"The regulation text below is the consolidated version in force on {tv['version']}, not the text "
                "as published. Judge that text and the law in force today.",
                "Provisions added or changed by an amendment may rest on powers named in the amending instrument's "
                "opening formula; those powers are included under cited_provisions. A provision inserted or worded "
                "by an Act (zákon) itself needs no delegation and must not be reported.",
                "Amended by:"]
        out += [f"- {a['id']} ({a['kind']}): {a['preamble']}" for a in tv["amendments"]] or ["- (not listed)"]
        out += ["</text_version>", ""]
    out.append("<cited_provisions>")
    for c in r["citations"]:
        if not c.get("anchor"):
            out.append(f"- whole-act reference to {c['target']}: „{c['text']}“")
            continue
        out.append(f"## {c.get('label')} of act {c['target']} (printed as „{c['text']}“)")
        for k in c["checks"]:
            if not k["found"]:
                out.append(f"[version {k['version']}: PROVISION NOT FOUND]")
                continue
            for t in reversed(k.get("lead_texts", [])):
                out.append(f"[version {k['version']}] lead-in of enclosing unit: {t}")
            out.append(f"[version {k['version']}] cited unit:\n{k['unit_text']}")
            if k.get("paragraf_text"):
                out.append(f"[version {k['version']}] enclosing section:\n{k['paragraf_text']}")
        st = (r["acts"].get(c["target"]) or {}).get("status") or {}
        if st.get("in_force") is False:
            by = f" by {', '.join(st['repealed_by'])}" if st.get("repealed_by") else ""
            on = f", last day in force {st['ends_on']}" if st.get("ends_on") else ""
            out.append(f"[status of the act] NO LONGER IN FORCE (repealed{by}{on}), so the provision is not in force")
        elif "current_found" in c:
            out.append(f"[current version of the act] provision still exists: {c['current_found']}")
        out.append("")
    out.append("</cited_provisions>\n")

    if r.get("back_references"):
        out.append("<provisions_referring_to_the_cited_ones>")
        out.append("Units of the current version of the cited acts that mention a cited provision.")
        for b in r["back_references"]:
            out.append(f"## {b['label']} of act {b['target']} (mentions {b['cites']})\n{b['text']}")
        out.append("</provisions_referring_to_the_cited_ones>\n")

    out.append("<other_enabling_clauses_in_cited_acts>")
    for t, a in r["acts"].items():
        vers = ", ".join(v["version"] for v in a["versions_checked"])
        out.append(f"## Act {t} {a.get('title', '')} (version(s): {vers})")
        for d in a["delegations"]:
            out.append(f"- [{d['anchor']}] {d['heading']}\n{d['text']}")
        out.append("")
    out.append("</other_enabling_clauses_in_cited_acts>\n")

    if lint_flags:
        out.append("<automatic_checks>")
        out += [f"- {f['code']} ({f['severity']}): {f['detail']}" for f in lint_flags]
        out.append("</automatic_checks>\n")

    body = reg["body"]
    if len(body) > MAX_BODY_CHARS:
        body = body[:MAX_BODY_CHARS] + f"\n[TEXT SHORTENED: {len(body) - MAX_BODY_CHARS} characters omitted]"
    out += ["<regulation_text>", body, "</regulation_text>"]
    return "\n".join(out)


# --------------------------------------------------------------------------------------
# Request construction
# --------------------------------------------------------------------------------------

def _system(text: str) -> list[dict]:
    return [{"type": "text", "text": text, "cache_control": {"type": "ephemeral"}}]


def analysis_params(r: dict, lint_flags: list[dict] | None, model: str, effort: str) -> dict:
    return dict(
        model=model,
        max_tokens=64000,
        system=_system(ANALYST_SYSTEM),
        thinking={"type": "adaptive"},
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": ANALYSIS_SCHEMA}},
        messages=[{"role": "user", "content": [
            {"type": "text", "text": render_record(r, lint_flags)},
            {"type": "text", "text": "Analyse this regulation as instructed and return the JSON result."},
        ]}],
    )


def verify_params(r: dict, analysis: dict, model: str, effort: str) -> dict:
    findings = "\n\n".join(f"### Finding {i}\n{json.dumps(f, ensure_ascii=False, indent=1)}"
                           for i, f in enumerate(analysis["findings"]))
    return dict(
        model=model,
        max_tokens=64000,
        system=_system(VERIFIER_SYSTEM),
        thinking={"type": "adaptive"},
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": VERIFY_SCHEMA}},
        messages=[{"role": "user", "content": [
            {"type": "text", "text": render_record(r)},
            {"type": "text", "text": f"<candidate_findings>\n{findings}\n</candidate_findings>\n\n"
                                     "Return one verdict per finding, using its index."},
        ]}],
    )


# --------------------------------------------------------------------------------------
# Execution
# --------------------------------------------------------------------------------------

def _parse_message(msg) -> dict:
    meta = {"model": msg.model, "stop_reason": msg.stop_reason,
            "usage": {k: getattr(msg.usage, k, None) for k in
                      ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")}}
    if msg.stop_reason == "refusal":
        sd = getattr(msg, "stop_details", None)
        return {"_error": "refusal", "_detail": getattr(sd, "category", None)} | meta
    if msg.stop_reason == "max_tokens":
        return {"_error": "max_tokens"} | meta
    text = next((b.text for b in msg.content if b.type == "text"), None)
    if text is None:
        return {"_error": "no_text"} | meta
    try:
        return json.loads(text) | {"_meta": meta}
    except json.JSONDecodeError as e:
        return {"_error": f"bad_json: {e}"} | meta


def run_live(client: anthropic.Anthropic, params: dict, fallbacks: bool = True) -> dict:
    """One streamed request. Uses server-side refusal fallbacks unless disabled."""
    try:
        if fallbacks:
            with client.beta.messages.stream(**params, betas=[FALLBACK_BETA], fallbacks="default") as s:
                msg = s.get_final_message()
        else:
            with client.messages.stream(**params) as s:
                msg = s.get_final_message()
    except anthropic.BadRequestError as e:
        return {"_error": f"bad_request: {e.message}"}
    except anthropic.RateLimitError:
        time.sleep(60)
        return run_live(client, params, fallbacks)
    except anthropic.APIStatusError as e:
        return {"_error": f"api_{e.status_code}: {e.message}"}
    except anthropic.APIConnectionError as e:
        return {"_error": f"connection: {e}"}
    return _parse_message(msg)


def submit_batch(client: anthropic.Anthropic, requests: list[tuple[str, dict]], state_file: Path) -> str:
    """requests: [(custom_id, params)]. Writes the batch id to state_file."""
    batch = client.messages.batches.create(requests=[
        {"custom_id": cid.replace("/", "-"), "params": p} for cid, p in requests
    ])
    state_file.write_text(json.dumps({"batch_id": batch.id, "ids": [c for c, _ in requests]}), encoding="utf-8")
    return batch.id


def collect_batch(client: anthropic.Anthropic, state_file: Path, poll: int = 60) -> dict[str, dict]:
    state = json.loads(state_file.read_text(encoding="utf-8"))
    bid = state["batch_id"]
    while client.messages.batches.retrieve(bid).processing_status != "ended":
        time.sleep(poll)
    results = {}
    for res in client.messages.batches.results(bid):
        rid = res.custom_id.replace("-", "/", 1)
        if res.result.type == "succeeded":
            results[rid] = _parse_message(res.result.message)
        else:
            results[rid] = {"_error": res.result.type}
    return results
