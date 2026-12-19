#!/usr/bin/env python3
"""
us-federal-register-cli — Zero-dependency Python 3 CLI for the official US Federal Register API.
Fetches live Executive Orders, Final Rules, Proposed Rules, Tariffs, SEC/FDA/EPA notices in JSON, CSV, or table format.
Zero API key required. Pure Python 3 stdlib.
"""

import argparse
import csv
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://www.federalregister.gov/api/v1/documents.json"

TYPE_MAP = {
    "rule": "RULE",
    "prorule": "PRORULE",
    "notice": "NOTICE",
    "presdoc": "PRESDOCU",
}


def fetch_documents(query: str = "", doc_type: str = "", agency: str = "", limit: int = 10):
    params = [
        ("per_page", str(max(1, min(limit, 100)))),
        ("order", "newest"),
    ]
    if query:
        params.append(("conditions[term]", query.strip()))
    if doc_type:
        mapped = TYPE_MAP.get(doc_type.lower(), doc_type.upper())
        params.append(("conditions[type][]", mapped))
    if agency:
        params.append(("conditions[agencies][]", agency.strip().lower()))

    url = f"{BASE_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "us-federal-register-cli/1.0 (+https://github.com/toanbt09091997/us-federal-register-cli)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Federal Register HTTP {e.code}: {body[:250]}") from e

    rows = []
    for item in data.get("results", []):
        agencies = [a.get("name", "") for a in (item.get("agencies") or []) if a.get("name")]
        rows.append(
            {
                "document_number": item.get("document_number", ""),
                "publication_date": item.get("publication_date", ""),
                "type": item.get("type", ""),
                "agencies": "; ".join(agencies[:3]),
                "title": (item.get("title") or "").strip(),
                "abstract": ((item.get("abstract") or "").replace("\n", " ").strip())[:240],
                "html_url": item.get("html_url", ""),
                "pdf_url": item.get("pdf_url", ""),
            }
        )
    return rows


def main():
    parser = argparse.ArgumentParser(
        description="Zero-dependency CLI for official US Federal Register Rules, Executive Orders & Notices."
    )
    parser.add_argument("--query", default="", help="Search keyword (e.g. tariff, ai, cybersecurity, securities)")
    parser.add_argument(
        "--type",
        choices=["", "rule", "prorule", "notice", "presdoc"],
        default="",
        help="Document type filter: rule, prorule, notice, presdoc (Executive Orders)",
    )
    parser.add_argument(
        "--agency",
        default="",
        help="Optional agency slug (e.g. securities-and-exchange-commission, food-and-drug-administration)",
    )
    parser.add_argument("--limit", type=int, default=5, help="Max results 1-100 (default: 5)")
    parser.add_argument("--format", choices=["json", "csv", "table"], default="table", help="Output format")
    parser.add_argument("--out", default="", help="Optional output file path")
    args = parser.parse_args()

    rows = fetch_documents(args.query, args.type, args.agency, args.limit)

    if args.format == "json":
        output = json.dumps({"count": len(rows), "results": rows}, indent=2, ensure_ascii=False)
    elif args.format == "csv":
        if not rows:
            output = ""
        else:
            from io import StringIO

            buf = StringIO()
            writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
            output = buf.getvalue()
    else:
        if not rows:
            output = "No matching US Federal Register documents found."
        else:
            lines = []
            for i, r in enumerate(rows, 1):
                lines.append(
                    f"{i}. [{r['publication_date']}] ({r['type']}) {r['document_number']} | {r['agencies'] or 'US Gov'} — {r['title'][:110]}\n   {r['html_url']}"
                )
            output = "\n".join(lines)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Saved {len(rows)} documents to {args.out}")
    else:
        print(output)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
