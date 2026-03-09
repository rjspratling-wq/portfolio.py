"""
COMP 163 - Introduction to Programming
Assignment: Chapter 7 - Course Schedule Formatter
Name: Royce Spratling
GitHub Username: r_spratling
Date: 2/24/2026
Description: Cleans messy course input data and prints a formatted schedule
AI Usage: Used AI to help make previously written code and understand formatting.
"""

# ============================================================
# Step 1: Input Parsing
# ============================================================

courses = []

print("Enter course data (format: code|title|days|time|room):")

while True:
    line = input()

    if line.strip() == "DONE":
        break

    # split input into fields and remove extra spaces
    fields = line.split("|")

    code = fields[0].strip().upper()
    title = fields[1].strip().title()
    days = fields[2].strip()
    time = fields[3].strip()
    room = fields[4].strip().title()

    # ============================================================
    # Step 3: Day Code Expansion
    # ============================================================

    # Convert to uppercase so lowercase input still works
    days_input = days.upper()

    full_days = []
    short_days = []

    for char in days_input:
        if char == "M":
            full_days.append("Monday")
            short_days.append("Mon")
        elif char == "T":
            full_days.append("Tuesday")
            short_days.append("Tue")
        elif char == "W":
            full_days.append("Wednesday")
            short_days.append("Wed")
        elif char == "R":
            full_days.append("Thursday")
            short_days.append("Thu")
        elif char == "F":
            full_days.append("Friday")
            short_days.append("Fri")

    days_full = "/".join(full_days)
    days_short = "/".join(short_days)

    # ============================================================
    # Step 4: Time Standardization
    # ============================================================

    time_clean = time.replace(" ", "")
    time_clean = time_clean.lower()

    if "am" in time_clean:
        time_parts = time_clean.replace("am", "").split(":")
        hour = time_parts[0]
        minute = time_parts[1]
        time_clean = f"{hour}:{minute} AM"
    elif "pm" in time_clean:
        time_parts = time_clean.replace("pm", "").split(":")
        hour = time_parts[0]
        minute = time_parts[1]
        time_clean = f"{hour}:{minute} PM"

    courses.append({
        "code": code,
        "title": title,
        "days_full": days_full,
        "days_short": days_short,
        "time": time_clean,
        "room": room
    })


# ============================================================
# Step 6: Output Schedule
# ============================================================

print("\n=== AGGIE COURSE SCHEDULE ===\n")

course_number = 1

for c in courses:

    print(f"COURSE {course_number}:")
    print(f"  Code:  {c['code']}")
    print(f"  Title: {c['title']}")
    print(f"  Days:  {c['days_full']}")
    print(f"  Time:  {c['time']}")
    print(f"  Room:  {c['room']}\n")

    course_number += 1


# ============================================================
# Schedule Summary
# ============================================================

print("=== SCHEDULE SUMMARY ===")
print(f"Total courses: {len(courses)}\n")


# ============================================================
# Step 5: Conflict Detection
# ============================================================

print("=== CONFLICT REPORT ===")

conflict_found = False

for i in range(len(courses)):
    for j in range(i + 1, len(courses)):

        c1 = courses[i]
        c2 = courses[j]

        # check if same time
        if c1["time"] == c2["time"]:

            days1 = c1["days_full"].split("/")
            days2 = c2["days_full"].split("/")

            shared_days = []

            for d in days1:
                if d in days2:
                    shared_days.append(d)

            if len(shared_days) > 0:

                conflict_found = True

                day_string = ", ".join(shared_days)

                print(f"{c1['code']} and {c2['code']} conflict on {day_string} at {c1['time']}")

if conflict_found == False:
    print("No conflicts detected.")


# ============================================================
# Formatted Printing
# ============================================================

print("\n=== FORMATTED FOR PRINTING ===")

for c in courses:
    print(f"{c['code']:<8}  {c['title']:<25}  {c['days_short']:<12}  {c['time']:<8}  {c['room']}")