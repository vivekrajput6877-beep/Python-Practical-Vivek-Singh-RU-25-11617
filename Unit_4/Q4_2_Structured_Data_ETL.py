# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 4 | Question: 4.2
"""Read student CSV, calculate statistics and export JSON, XML and HTML."""

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from html import escape

CSV_FILE = Path("students.csv")
records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["1", "Aarav", "CSE", "88", "Active"],
    ["2", "Riya", "ECE", "76", "Active"],
    ["3", "Kabir", "CSE", "92", "Active"],
    ["4", "Anaya", "ME", "67", "Inactive"],
    ["5", "Ishaan", "ECE", "81", "Active"],
    ["6", "Meera", "CSE", "59", "Active"],
    ["7", "Vivaan", "ME", "73", "Active"],
    ["8", "Sara", "ECE", "95", "Active"],
    ["9", "Arjun", "CSE", "84", "Active"],
    ["10", "Diya", "ME", "78", "Inactive"],
]

with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(records)

with CSV_FILE.open(newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

scores = [int(row["Score"]) for row in data]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(int(row["Score"]))

threshold = 75
qualified = [row for row in data if int(row["Score"]) >= threshold]
summary = {
    "overall": {"mean": round(statistics.mean(scores), 2),
                "min": min(scores), "max": max(scores), "count": len(scores)},
    "by_branch": {
        branch: {"mean": round(statistics.mean(values), 2),
                 "min": min(values), "max": max(values), "count": len(values)}
        for branch, values in groups.items()
    },
    "threshold": threshold,
    "qualified_records": qualified,
}

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)

root = ET.Element("Students")
for row in qualified:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = value
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(row[key]))}</td>" for key in row) + "</tr>"
    for row in data
)
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:30px;background:#f4f7fb}}
table{{border-collapse:collapse;width:100%;background:white}}
th,td{{border:1px solid #ccd;padding:10px;text-align:left}}
th{{background:#24476b;color:white}} tr:nth-child(even){{background:#edf3f8}}</style>
</head><body><h1>Student Score Report</h1>
<p>Mean: {statistics.mean(scores):.2f} | Minimum: {min(scores)} | Maximum: {max(scores)}
| Qualified (score ≥ {threshold}): {len(qualified)}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{table_rows}</table></body></html>"""
Path("students.html").write_text(html, encoding="utf-8")

print("Overall summary:", summary["overall"])
print("Branch summary:", summary["by_branch"])
print(f"Qualified students (score >= {threshold}):", len(qualified))
print("Created students.csv, students.json, students.xml and students.html.")
