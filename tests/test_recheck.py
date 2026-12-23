import json

from sklegal import batches, report

VERDICT = {"finding_index": 0, "verdict": "REBUTTED", "strongest_defence": "x",
           "revised_gap_type": "OTHER", "revised_practical_consequence": "", "human_checks": []}
FINDING = {"provision": "§ 1", "regulation_quote": "q", "gap_type": "OTHER", "closest_delegation": "",
           "delegation_quote": "", "uncited_basis_that_would_cover_it": "", "explanation": "e",
           "practical_consequence": "p", "harm_potential": "low", "confidence": "low"}


def test_recheck_needs_one_verdict_per_earlier_finding():
    obj = {"verdicts": [VERDICT], "new_findings": [FINDING], "limitations": ""}
    assert batches.check_result("recheck", obj, 1) == []
    assert batches.check_result("recheck", obj, 2)


def test_report_takes_recheck_verdicts_and_new_findings(tmp_path):
    for stage, obj in (("analysis", {"findings": [FINDING]}),
                       ("verify", {"verdicts": [VERDICT | {"verdict": "CONFIRMED"}]}),
                       ("recheck", {"verdicts": [VERDICT], "new_findings": [FINDING | {"provision": "§ 2"}]})):
        (tmp_path / stage).mkdir()
        (tmp_path / stage / "2000-0001.json").write_text(json.dumps(obj), encoding="utf-8")
    got = {r["finding"]["provision"]: r["verdict"] for r in report.collect(tmp_path)}
    assert got == {"§ 1": "REBUTTED", "§ 2": None}


def test_report_applies_confirm_verdicts_to_the_added_findings(tmp_path):
    for stage, obj in (("analysis", {"findings": [FINDING]}),
                       ("recheck", {"verdicts": [VERDICT], "new_findings": [FINDING | {"provision": "§ 2"}]}),
                       ("confirm", {"verdicts": [VERDICT | {"verdict": "CONFIRMED"}]})):
        (tmp_path / stage).mkdir()
        (tmp_path / stage / "2000-0001.json").write_text(json.dumps(obj), encoding="utf-8")
    got = {r["finding"]["provision"]: r["verdict"] for r in report.collect(tmp_path)}
    assert got == {"§ 1": "REBUTTED", "§ 2": "CONFIRMED"}
