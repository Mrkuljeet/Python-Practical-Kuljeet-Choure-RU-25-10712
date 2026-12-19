# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML)

"""Reads student records from CSV, computes overall and group-wise summary
statistics, filters records meeting a score threshold, and exports outputs
simultaneously to JSON, XML, and a styled HTML table report."""

from collections import defaultdict
import csv
import html
import json
from pathlib import Path
import xml.etree.ElementTree as ET

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "student_records.csv"
JSON_PATH = BASE_DIR / "cleaned_records.json"
XML_PATH = BASE_DIR / "cleaned_records.xml"
HTML_PATH = BASE_DIR / "report.html"

SCORE_THRESHOLD = 75.0


def create_sample_csv(path: Path) -> None:
    """Create a sample CSV file with 12 student records."""
    rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        ["S101", "Kuljeet Choure", "CSE", "91.5", "Active"],
        ["S102", "Ananya Sharma", "CSE", "86.0", "Active"],
        ["S103", "Rohan Verma", "ECE", "72.5", "Active"],
        ["S104", "Priya Nair", "IT", "88.0", "Active"],
        ["S105", "Aman Gupta", "ME", "64.0", "Inactive"],
        ["S106", "Sneha Patel", "ECE", "79.5", "Active"],
        ["S107", "Vikram Joshi", "CSE", "76.0", "Active"],
        ["S108", "Neha Kulkarni", "IT", "93.0", "Active"],
        ["S109", "Arjun Mehta", "ME", "78.5", "Active"],
        ["S110", "Kavya Rao", "ECE", "69.0", "Active"],
        ["S111", "Siddharth Das", "IT", "74.5", "Inactive"],
        ["S112", "Pooja Iyer", "CSE", "84.5", "Active"],
    ]
    with open(path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(rows)


def read_and_transform(path: Path) -> tuple[list[dict], list[dict], dict]:
    """Read CSV records, compute statistics, and filter qualifying records."""
    records: list[dict] = []
    branch_scores: dict[str, list[float]] = defaultdict(list)

    with open(path, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            cleaned = {
                "ID": row["ID"].strip(),
                "Name": row["Name"].strip(),
                "Branch": row["Branch"].strip().upper(),
                "Score": float(row["Score"]),
                "Status": row["Status"].strip().title(),
            }
            records.append(cleaned)
            branch_scores[cleaned["Branch"]].append(cleaned["Score"])

    all_scores = [r["Score"] for r in records]
    group_stats = {}
    for branch, scores in sorted(branch_scores.items()):
        group_stats[branch] = {
            "count": len(scores),
            "mean": round(sum(scores) / len(scores), 2),
            "min": min(scores),
            "max": max(scores),
        }

    summary = {
        "total_records": len(records),
        "threshold": SCORE_THRESHOLD,
        "overall_mean": round(sum(all_scores) / len(all_scores), 2),
        "overall_min": min(all_scores),
        "overall_max": max(all_scores),
        "group_statistics": group_stats,
    }

    filtered = [
        rec for rec in records
        if rec["Score"] >= SCORE_THRESHOLD and rec["Status"] == "Active"
    ]
    summary["filtered_count"] = len(filtered)
    return records, filtered, summary


def export_json(path: Path, filtered: list[dict], summary: dict) -> None:
    """Export summary statistics and filtered records to formatted JSON."""
    payload = {
        "metadata": {
            "source": CSV_PATH.name,
            "filter_rule": f"Score >= {SCORE_THRESHOLD} and Status == Active",
        },
        "summary_statistics": summary,
        "filtered_records": filtered,
    }
    with open(path, "w", encoding="utf-8") as json_file:
        json.dump(payload, json_file, indent=4)


def export_xml(path: Path, filtered: list[dict], summary: dict) -> None:
    """Export summary statistics and filtered records to structured XML."""
    root = ET.Element("StudentETLReport")

    summary_el = ET.SubElement(root, "SummaryStatistics")
    for key in ("total_records", "filtered_count", "threshold", "overall_mean", "overall_min", "overall_max"):
        child = ET.SubElement(summary_el, key)
        child.text = str(summary[key])

    groups_el = ET.SubElement(summary_el, "GroupStatistics")
    for branch, stats in summary["group_statistics"].items():
        branch_el = ET.SubElement(groups_el, "Branch", name=branch)
        for stat_key, stat_val in stats.items():
            stat_el = ET.SubElement(branch_el, stat_key)
            stat_el.text = str(stat_val)

    records_el = ET.SubElement(root, "FilteredRecords")
    for rec in filtered:
        rec_el = ET.SubElement(records_el, "Student", id=rec["ID"])
        for field in ("Name", "Branch", "Score", "Status"):
            field_el = ET.SubElement(rec_el, field)
            field_el.text = str(rec[field])

    ET.indent(root, space="  ")
    tree = ET.ElementTree(root)
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export_html(path: Path, filtered: list[dict], summary: dict) -> None:
    """Generate a styled HTML table report for the ETL output."""
    group_rows = "\n".join(
        f"<tr><td>{html.escape(branch)}</td><td>{st['count']}</td>"
        f"<td>{st['mean']:.2f}</td><td>{st['min']:.1f}</td><td>{st['max']:.1f}</td></tr>"
        for branch, st in summary["group_statistics"].items()
    )
    record_rows = "\n".join(
        f"<tr><td>{html.escape(r['ID'])}</td><td>{html.escape(r['Name'])}</td>"
        f"<td>{html.escape(r['Branch'])}</td><td>{r['Score']:.1f}</td>"
        f"<td><span class='badge'>{html.escape(r['Status'])}</span></td></tr>"
        for r in filtered
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Structured Data ETL Report</title>
  <style>
    body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 32px; background: #f4f6f9; color: #1e293b; }}
    .container {{ max-width: 920px; margin: auto; background: #ffffff; padding: 28px; border-radius: 10px; box-shadow: 0 4px 14px rgba(0,0,0,0.08); }}
    h1 {{ margin-top: 0; color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 10px; }}
    h2 {{ color: #1e40af; margin-top: 26px; }}
    .cards {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin: 18px 0; }}
    .card {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 12px 14px; border-radius: 6px; }}
    .card small {{ color: #475569; display: block; }}
    .card strong {{ font-size: 1.25rem; color: #0f172a; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
    th, td {{ padding: 10px 12px; border-bottom: 1px solid #e2e8f0; text-align: left; }}
    th {{ background: #1e293b; color: #ffffff; }}
    tr:nth-child(even) {{ background: #f8fafc; }}
    .badge {{ background: #dcfce7; color: #166534; padding: 3px 8px; border-radius: 12px; font-size: 0.85rem; font-weight: 600; }}
  </style>
</head>
<body>
  <div class="container">
    <h1>Structured Data ETL Pipeline Report</h1>
    <p>Filter Criteria: <strong>Score &ge; {summary['threshold']}</strong> and <strong>Status = Active</strong></p>
    <div class="cards">
      <div class="card"><small>Total Records</small><strong>{summary['total_records']}</strong></div>
      <div class="card"><small>Filtered Records</small><strong>{summary['filtered_count']}</strong></div>
      <div class="card"><small>Overall Mean</small><strong>{summary['overall_mean']:.2f}</strong></div>
      <div class="card"><small>Min / Max Score</small><strong>{summary['overall_min']:.1f} / {summary['overall_max']:.1f}</strong></div>
    </div>
    <h2>Branch-Wise Summary Statistics</h2>
    <table>
      <thead><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr></thead>
      <tbody>{group_rows}</tbody>
    </table>
    <h2>Filtered Qualifying Records</h2>
    <table>
      <thead><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr></thead>
      <tbody>{record_rows}</tbody>
    </table>
  </div>
</body>
</html>
"""
    with open(path, "w", encoding="utf-8") as html_file:
        html_file.write(html_doc)


def main() -> None:
    """Execute the full CSV -> JSON, XML, and HTML ETL pipeline."""
    create_sample_csv(CSV_PATH)
    records, filtered, summary = read_and_transform(CSV_PATH)
    export_json(JSON_PATH, filtered, summary)
    export_xml(XML_PATH, filtered, summary)
    export_html(HTML_PATH, filtered, summary)

    print("=" * 62)
    print("          UNIT 4.2: STRUCTURED DATA ETL PIPELINE")
    print("=" * 62)
    print(f"Total CSV Records Read : {len(records)}")
    print(f"Filtered Records (>=75): {len(filtered)}")
    print(f"Overall Mean/Min/Max   : {summary['overall_mean']} / {summary['overall_min']} / {summary['overall_max']}")
    print("\nBranch Summary:")
    for branch, st in summary["group_statistics"].items():
        print(f"  {branch:<5} -> count={st['count']}, mean={st['mean']:.2f}, min={st['min']}, max={st['max']}")
    print("\nGenerated Outputs:")
    for out_file in (CSV_PATH, JSON_PATH, XML_PATH, HTML_PATH):
        print(f"  - {out_file.name}")


if __name__ == "__main__":
    main()
