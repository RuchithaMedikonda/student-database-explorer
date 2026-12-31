
import pandas as pd

# Read the student CSV file
df = pd.read_csv("student_records.csv")

print("ORIGINAL STUDENT DATA")
print(df)

# --------------------------------
# C1: ATTENDANCE APPEALS
# --------------------------------

eligible = (
    (df["Attendance"] < 75) &
    (df["Marks"] >= 60) &
    (df["Backlogs"] == 0)
)

appeals = df[eligible].sort_values(
    by="Marks",
    ascending=False
)

# Save eligible students
appeals.to_csv("sprint_attendance_appeals.csv", index=False)

print("\nC1: ELIGIBLE ATTENDANCE APPEALS")
print(appeals)

print("\nTotal eligible students:", len(appeals))


# --------------------------------
# C2: STUDENT STATUS
# --------------------------------

df["Status"] = pd.cut(
    df["Marks"],
    bins=[-float("inf"), 39, 74, float("inf")],
    labels=["Fail", "Pass", "Distinction"]
)

print("\nC2: STUDENT STATUS")
print(df[["Marks", "Status"]])

proportions = df["Status"].value_counts(normalize=True)

print("\nSTATUS PROPORTIONS")
print(proportions)

print("\nTotal proportion:", proportions.sum())


# --------------------------------
# C3: EVIDENCE-BASED SENTENCE
# --------------------------------

total_students = len(df)
eligible_count = len(appeals)

percentage = (eligible_count / total_students) * 100

print("\nC3: FINDING")
print(
    f"{eligible_count} out of {total_students} students "
    f"({percentage:.1f}%) qualify for attendance appeals, "
    "based on attendance below 75, marks of at least 60, "
    "and zero backlogs."
)

# Compare using a new roll:
# Generate a new CSV with a different seed,
# then run this script against that CSV.
