#!/usr/bin/env python3
"""
Fetch dated arXiv abstracts (2019-2026) across three fields, to track the diffusion of
AI-register vocabulary into human-authored scientific writing over time.

Fields:
  cs.CL   — computational linguistics (high LLM-author adoption AND NLP topic)
  math.PR — probability (control: no NLP topic; AI-register words have no topical reason here)
  q-bio.NC— neuroscience (second control field)

Output: data/raw/arxiv_abstracts.jsonl  (resumable; one line per abstract).
arXiv API is rate-limited; we sleep 3s between calls and page in blocks of 200.
"""
import json
import os
import re
import time
import html
import httpx
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
OUTF = os.path.join(HERE, "..", "data", "raw", "arxiv_abstracts.jsonl")
os.makedirs(os.path.dirname(OUTF), exist_ok=True)

FIELDS = ["cs.CL", "math.PR", "q-bio.NC"]
YEARS = list(range(2019, 2027))
MAX_PER = 800           # cap abstracts per field-year (balanced sample)
PAGE = 200
ATOM = "{http://www.w3.org/2005/Atom}"


def fetch_page(cat, year, start):
    q = f"cat:{cat} AND submittedDate:[{year}01010000 TO {year}12312359]"
    r = httpx.get("https://export.arxiv.org/api/query",
                  params={"search_query": q, "start": start, "max_results": PAGE,
                          "sortBy": "submittedDate", "sortOrder": "ascending"},
                  timeout=60, follow_redirects=True)
    r.raise_for_status()
    root = ET.fromstring(r.text)
    out = []
    for e in root.findall(ATOM + "entry"):
        summ = e.findtext(ATOM + "summary") or ""
        pub = e.findtext(ATOM + "published") or ""
        aid = e.findtext(ATOM + "id") or ""
        summ = html.unescape(re.sub(r"\s+", " ", summ)).strip()
        if summ and pub:
            out.append({"field": cat, "year": year, "id": aid.split("/")[-1],
                        "published": pub[:10], "abstract": summ})
    return out


def main():
    done = set()
    if os.path.exists(OUTF):
        with open(OUTF, encoding="utf-8") as f:
            for line in f:
                try:
                    d = json.loads(line)
                    done.add((d["field"], d["year"]))
                except Exception:
                    pass
    with open(OUTF, "a", encoding="utf-8") as out:
        for cat in FIELDS:
            for year in YEARS:
                if (cat, year) in done:
                    print(f"  skip {cat} {year} (done)")
                    continue
                got, start, seen_ids = 0, 0, set()
                while got < MAX_PER:
                    try:
                        page = fetch_page(cat, year, start)
                    except Exception as e:
                        print(f"  err {cat} {year} start={start}: {str(e)[:60]}")
                        time.sleep(5)
                        break
                    if not page:
                        break
                    new = 0
                    for rec in page:
                        if rec["id"] in seen_ids:
                            continue
                        seen_ids.add(rec["id"])
                        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        got += 1
                        new += 1
                        if got >= MAX_PER:
                            break
                    out.flush()
                    start += PAGE
                    time.sleep(3)
                    if new == 0:
                        break
                print(f"  {cat} {year}: {got} abstracts")
    # tally
    tally = {}
    with open(OUTF, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            tally[(d["field"], d["year"])] = tally.get((d["field"], d["year"]), 0) + 1
    print("\nCounts per field-year:")
    for cat in FIELDS:
        print("  ", cat, {y: tally.get((cat, y), 0) for y in YEARS})


if __name__ == "__main__":
    main()
