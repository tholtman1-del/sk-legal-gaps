"""Whether a regulation, the acts it amends and the acts it cites are in force on a date.

Slov-Lex gives each predpis a history of consolidated versions with effective-from/to
dates. A version whose end date is in the future means a repeal (or a time limit) is
already scheduled. The "Predpis je zrušený" relation is set as soon as a repealing act
is published, so on its own it does not show that the repeal has taken effect.
"""

from __future__ import annotations

from datetime import date

from . import parse as P


def status(hist: list[P.Version], relations: dict | None = None, today: date | None = None) -> dict:
    """{'in_force', 'ends_on', 'starts_on', 'repealed_by'} for one predpis."""
    today = today or date.today()
    repealed_by = (relations or {}).get("Predpis je zrušený", [])
    dated = [v for v in hist if v.valid_from]
    if not dated:  # only the promulgated text: fall back on the relations panel
        return {"in_force": not repealed_by, "ends_on": None, "starts_on": None, "repealed_by": repealed_by}
    cur = P.version_on(dated, today)
    ends = dated[-1].valid_to  # later versions may follow the current one; the act ends with the last
    return {"in_force": cur is not None, "ends_on": str(ends) if ends else None,
            "starts_on": str(dated[0].valid_from), "repealed_by": repealed_by}

def spent_amendment(is_amendment: bool, base_status: dict[str, dict]) -> bool:
    """An amending regulation has no content of its own once every act it amends has lapsed."""
    return bool(is_amendment and base_status and all(
        not s["in_force"] and s.get("ends_on") for s in base_status.values()))
