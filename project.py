"""Day 6 project: turn a messy leads file into a weekly report.

Reuse your earlier work: clean_name, normalize_phone, is_valid_email...
Check yourself with:  python -m pytest tests/test_project.py
Then run it:          python project.py
"""
import csv

from day1 import clean_name
from day2 import is_valid_email, normalize_phone


def load_leads(path):
    """Read the CSV file and return a list of dictionaries, one per row."""
    # raise NotImplementedError
    dictlist = []
    with open('leads.csv', "r") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            dictlist.append(row)

    return dictlist


def clean_leads(rows):
    """Return a new list of cleaned leads. Do not change `rows`.

    For each row:
    - name   : use clean_name
    - phone  : use normalize_phone (None if invalid)
    - email  : trimmed and lower case, or None if invalid
    - source : trimmed and lower case, or "unknown" if empty
    - status : trimmed and lower case
    Then:
    - Drop a lead that has neither a valid phone nor a valid email.
    - Drop repeats. A lead repeats an earlier kept lead if it has the same
      phone or the same email (None never matches). Keep the first one.
    """
    # raise NotImplementedError
    seenphones = set()
    seenemails = set()
    clean_rows = []
    for row in rows:
        therow = row.copy()

        # if therow["phone"] is None and therow["email"] is None:
        #     continue

        therow["name"] = clean_name(therow["name"])
        therow["phone"] = normalize_phone(therow["phone"])
        theemail = therow["email"].strip().lower()
        if is_valid_email(theemail):
            therow["email"] = theemail
        else:
            therow["email"] = None

        thesource = therow["source"].strip().lower()
        if thesource == "":
            therow["source"] = "unknown"
        else:
            therow["source"] = thesource

        thestatus = therow["status"].strip().lower()
        therow["status"] = thestatus

        if therow["phone"] is None and therow["email"] is None:
            continue

        if therow["phone"] in seenphones:
            continue
        if therow["email"] in seenemails:
            continue

        if therow["phone"] is not None:
            seenphones.add(therow["phone"])

        if therow["email"] is not None:
            seenemails.add(therow["email"])

        clean_rows.append(therow)

    return clean_rows
        


def summarize(leads):
    """Return a dictionary:

    {
      "total": 3,
      "by_source": {
          "google": {"leads": 2, "joined": 1, "rate": 50.0},
          ...
      },
      "best_source": "google",
    }
    "joined" counts leads whose status is "joined".
    "rate" is joined / leads as a percentage, to 1 decimal.
    "best_source" has the highest rate. Break ties by more leads, then A to Z.
    With no leads: total 0, by_source {}, best_source None.
    """
    # raise NotImplementedError
    # loop through the leads
    finaldict={}
    sourcedict = {}
    sourceset = set()
    sourceleads = {}
    for lead in leads:
        if lead["source"] in sourceset:
            sourceleads[lead["source"]].append(lead)
        else:
            sourceleads[lead["source"]] = []
            sourceleads[lead["source"]].append(lead)
            sourceset.add(lead["source"])

    bestsource = None
    for source in sourceset:
        numleads = len(sourceleads[source])
        joined = 0
        for row in sourceleads[source]:
            if row["status"] == "joined":
                joined += 1

        rate = round(joined/numleads*100, 1)

        sourcedict[source] = {"leads":numleads, "joined":joined, "rate":rate}
        currentrate = sourcedict[source]["rate"]
        if bestsource is None or currentrate > sourcedict[bestsource]["rate"]:
            bestsource = source
        if currentrate == sourcedict[bestsource]["rate"]:
            if sourcedict[source]["leads"] > sourcedict[bestsource]["leads"]:
                bestsource = source
            elif sourcedict[source]["leads"] == sourcedict[bestsource]["leads"] and source < bestsource:
                bestsource = source

    finaldict["total"] = len(leads)
    finaldict["by_source"] = sourcedict
    finaldict["best_source"] = bestsource

    return finaldict 
        


def main():
    """Load leads.csv, clean and summarise it, then print a readable report
    and save the same text to report.txt. The layout is your choice."""
    # raise NotImplementedError
    leads = load_leads("leads.csv")
    cleanleads = clean_leads(leads)
    summarized_leads = summarize(cleanleads)

    lines = []
    lines.append("LEADS REPORT")
    lines.append("----------------")
    lines.append(f"Total number of leads: {summarized_leads['total']}\n")

    for name, info in summarized_leads["by_source"].items():
        lines.append(f"{name}: {info['leads']} leads, {info['joined']} joined ({info['rate']}%)")

    lines.append(f"\nBest source: {summarized_leads['best_source']}")


    report = "\n".join(lines)
    print(report)

    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report)


if __name__ == "__main__":
    main()
