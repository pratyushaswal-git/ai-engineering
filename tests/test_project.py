import copy
from pathlib import Path
from project import clean_leads, load_leads, summarize

CSV = Path(__file__).parent.parent / "leads.csv"


def row(name="A", phone="", email="", source="google", status="new"):
    return {"name": name, "phone": phone, "email": email, "source": source, "status": status}


def test_load():
    rows = load_leads(CSV)
    assert len(rows) == 15
    assert rows[1]["email"] == "ravi@example.com"


def test_clean_one_row():
    rows = [row("  asha   RAWAT ", "+91 90000-00001", " Asha@Example.com ", " Google ", "Joined")]
    before = copy.deepcopy(rows)
    assert clean_leads(rows) == [{"name": "Asha Rawat", "phone": "9000000001", "email": "asha@example.com",
                                  "source": "google", "status": "joined"}]
    assert rows == before, "clean_leads must not change its input"


def test_drops_unreachable_and_fills_source():
    assert clean_leads([row(phone="123", email="bad")]) == []
    assert clean_leads([row(phone="9000000001", source=" ")])[0]["source"] == "unknown"


def test_drops_repeats_but_not_missing_values():
    assert len(clean_leads([row(phone="9000000001"), row(phone="+919000000001")])) == 1
    assert len(clean_leads([row(email="a@x.com"), row(email="A@x.com")])) == 1
    assert len(clean_leads([row(phone="9000000001"), row(phone="9000000002")])) == 2


def test_full_report():
    s = summarize(clean_leads(load_leads(CSV)))
    assert s["total"] == 11
    assert s["by_source"] == {
        "google": {"leads": 4, "joined": 2, "rate": 50.0},
        "instagram": {"leads": 4, "joined": 2, "rate": 50.0},
        "unknown": {"leads": 1, "joined": 1, "rate": 100.0},
        "referral": {"leads": 2, "joined": 1, "rate": 50.0},
    }
    assert s["best_source"] == "unknown"


def test_ties_and_empty():
    def lead(source, status):
        return {"source": source, "status": status}
    tie = [lead("b", "joined"), lead("a", "joined"), lead("c", "joined"), lead("c", "joined")]
    assert summarize(tie)["best_source"] == "c"
    assert summarize(tie[:2])["best_source"] == "a"
    assert summarize([]) == {"total": 0, "by_source": {}, "best_source": None}
