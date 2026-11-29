"""Title Case per the site's rule (agreed 2026-11-28):
capitalize every word except a, an, the, and, or, for, to, of, in, on, at, by,
unless it is the first or last word. Words with capitals after the first letter
(OFNHP, KSMC, RNs, AFT+, PeaceHealth) are left exactly as they are.
Hyphenated words capitalize each part (Short-Staffed)."""
import re
SMALL = {"a","an","the","and","or","for","to","of","in","on","at","by"}

def _word(w, force):
    core = re.sub(r"^[^\w]+|[^\w+]+$", "", w)          # strip punctuation for tests
    if not core: return w
    if any(c.isupper() for c in core[1:]) or core.isupper() and len(core) > 1:
        return w                                        # acronym / brand: keep
    if "." in core or "@" in core or core[0].isdigit():
        return w                                        # web address, email, number: keep
    if "-" in core:
        return "-".join(_word(p, True) for p in w.split("-"))
    if not force and core.lower() in SMALL:
        return w.lower()
    i = next(i for i,c in enumerate(w) if c.isalpha() or c.isdigit())
    return w[:i] + w[i].upper() + w[i+1:]

def title_case(s):
    words = s.split(" ")
    out = []
    for n, w in enumerate(words):
        prev = words[n-1] if n else ""
        # first/last word, after a colon, or opening a parenthesis starts a phrase
        force = n == 0 or n == len(words)-1 or prev.endswith(":") or w.startswith("(")
        out.append(_word(w, force))
    return " ".join(out)

if __name__ == "__main__":
    tests = {
      "Latest from OFNHP": "Latest From OFNHP",
      "Benefits come with membership": "Benefits Come With Membership",
      "Stronger together, safer for patients": "Stronger Together, Safer for Patients",
      "Short-staffed, missed a break, or mandated to stay?": "Short-Staffed, Missed a Break, or Mandated to Stay?",
      "OFNHP files for a federal injunction to stop Kaiser's layoffs": "OFNHP Files for a Federal Injunction to Stop Kaiser's Layoffs",
      "Inpatient RNs at KSMC & KWMC": "Inpatient RNs at KSMC & KWMC",
      "AFT+ member discounts and services": "AFT+ Member Discounts and Services",
      "File a grievance": "File a Grievance",
      "Save the union's number": "Save the Union's Number",
      "Contact the union office": "Contact the Union Office",
      "St. Charles (Bend)": "St. Charles (Bend)",
      "The union is us": "The Union Is Us",
      "Page not found": "Page Not Found",
      "Search the current site, ofnhp.aft.org": "Search the Current Site, ofnhp.aft.org",
      "See what's in the TA": "See What's in the TA",
      "Open the packet (PDF)": "Open the Packet (PDF)",
      "Call (503) 657-9974": "Call (503) 657-9974",
      "Full details on the current site →": "Full Details on the Current Site →",
      "Adventist Health Columbia Gorge (The Dalles)": "Adventist Health Columbia Gorge (The Dalles)",
    }
    bad = [(k, title_case(k), v) for k, v in tests.items() if title_case(k) != v]
    print("all tests pass" if not bad else bad)
