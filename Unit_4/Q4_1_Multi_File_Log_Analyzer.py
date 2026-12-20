# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 4 | Question: 4.1
"""Create and analyze a sample server log, then write report and audit files."""

from collections import Counter
from datetime import datetime
import re

sample_lines = [
    "2026-12-20 09:00:01 INFO Server started successfully",
    "2026-12-20 09:02:14 INFO User login successful",
    "2026-12-20 09:05:33 WARNING Disk space getting low",
    "2026-12-20 09:07:42 ERROR Database connection failed",
    "2026-12-20 09:09:10 INFO Retrying database connection",
    "2026-12-20 09:10:12 INFO Database connection restored",
    "2026-12-20 09:12:00 WARNING High memory usage detected",
    "2026-12-20 09:14:25 INFO Backup process started",
    "2026-12-20 09:18:40 INFO Backup process completed",
    "2026-12-20 09:20:05 ERROR File not found during upload",
    "2026-12-20 09:22:11 INFO Upload request received",
    "2026-12-20 09:24:30 INFO Upload completed successfully",
    "2026-12-20 09:26:45 WARNING Slow response from server",
    "2026-12-20 09:28:00 INFO Cache cleared",
    "2026-12-20 09:30:15 ERROR Authentication failed",
    "2026-12-20 09:32:20 INFO User logout successful",
    "2026-12-20 09:34:10 INFO Scheduled task started",
    "2026-12-20 09:36:55 WARNING CPU usage is high",
    "2026-12-20 09:39:00 INFO Scheduled task completed",
    "2026-12-20 09:41:30 ERROR Network timeout occurred",
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {level: sum(f" {level} " in line for line in lines)
            for level in ("INFO", "WARNING", "ERROR")}
words = re.findall(r"\b[a-zA-Z]+\b", " ".join(lines).lower())
top_words = Counter(words).most_common(5)
characters = sum(len(line) for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {characters}",
    "Severity counts:",
]
report.extend(f"  {level}: {count}" for level, count in severity.items())
report.append("Top 5 frequent words:")
report.extend(f"  {word}: {count}" for word, count in top_words)

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt.")
