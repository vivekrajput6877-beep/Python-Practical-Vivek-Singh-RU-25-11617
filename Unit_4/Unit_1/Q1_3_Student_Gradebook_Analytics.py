# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 1 | Question: 1.3
"""Store student records in nested tuples and display gradebook analytics."""

students = []
n = int(input("Number of students: "))
if n <= 0:
    raise ValueError("Number of students must be positive.")

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (0-100): ")) for j in range(4))
    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")
    students.append((roll, name, marks))

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

results = []
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    results.append((roll, name, marks, total, percentage, grade(percentage)))

ranked = tuple(row[1] for row in sorted(results, key=lambda row: row[4], reverse=True))
topper = max(results, key=lambda row: row[4])
lowest = min(results, key=lambda row: row[4])
averages = tuple(sum(s[2][j] for s in students) / n for j in range(4))
passed_all = sum(all(mark >= 40 for mark in row[2]) for row in results)

print("\nROLL   NAME                 TOTAL   PERCENT   GRADE")
for roll, name, marks, total, percentage, letter in results:
    print(f"{roll:<6} {name:<20} {total:>5.1f}   {percentage:>6.2f}%   {letter}")
print(f"\nClass topper: {topper[1]} ({topper[4]:.2f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[4]:.2f}%)")
print("Subject-wise averages:", tuple(round(x, 2) for x in averages))
print("Students passing all subjects:", passed_all)
print("Ranked tuple of names:", ranked)
