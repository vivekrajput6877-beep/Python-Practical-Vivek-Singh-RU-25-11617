# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 5 | Question: 5.2
"""Analyze 20 students and save bar, pie and histogram charts."""

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student {i:02d}" for i in range(1, 21)],
    "Python": [78, 85, 92, 67, 73, 88, 95, 61, 80, 76, 84, 90, 58, 71, 86, 93, 69, 82, 77, 89],
    "Maths":  [72, 81, 89, 70, 75, 84, 91, 64, 78, 73, 87, 88, 60, 74, 82, 96, 68, 85, 79, 90],
    "DBMS":   [80, 79, 94, 65, 77, 86, 93, 62, 83, 75, 85, 91, 57, 72, 88, 90, 70, 81, 76, 87],
    "English":[88, 82, 90, 74, 80, 91, 96, 68, 85, 79, 83, 89, 65, 77, 87, 94, 72, 84, 81, 92],
    "OS":     [75, 87, 91, 69, 72, 89, 94, 66, 81, 78, 86, 92, 59, 73, 84, 95, 71, 83, 80, 88],
}
df = pd.DataFrame(data)
subjects = ["Python", "Maths", "DBMS", "English", "OS"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(df["Percentage"], bins=[-1, 40, 60, 75, 90, 101],
                     labels=["F", "D", "C", "B", "A"], right=False)

averages = df[subjects].mean()
print("Subject averages:\n", averages.round(2))
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))
grade_counts = df["Grade"].value_counts().sort_index()

# (a) Bar chart: average marks by subject
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.legend()
ax.bar_label(bars, fmt="%.1f", padding=3)
fig.tight_layout()
fig.savefig("average_marks_bar.png", dpi=300)
plt.close(fig)

# (b) Pie chart: grade distribution
fig, ax = plt.subplots(figsize=(7, 6))
counts = grade_counts[grade_counts > 0]
explode = [0.1 if value == counts.max() else 0 for value in counts]
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90,
       explode=explode, shadow=True)
ax.set_title("Student Grade Distribution")
ax.legend(counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# (c) Histogram: overall percentage distribution
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=7, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved three high-resolution charts and student_performance.csv.")
