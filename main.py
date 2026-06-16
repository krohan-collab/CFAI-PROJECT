
import csv
from collections import deque

# =====================================================
# AI BASED EXAMINATION SEATING ARRANGEMENT SYSTEM
# CO1 - Problem Formulation
# CO2 - BFS Search
# CO3 - Constraint Satisfaction
# CO4 - Decision Agent
# CO5 - Uncertainty Reasoning
# CO6 - Integrated AI System
# =====================================================

students = []
halls = []
subjects = []
rooms = []
invigilators = []
attendance = []
seating = []

# ---------------------- LOADERS ----------------------

def load_csv(filename, target):
    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                target.append(row)
        print(f"{filename} loaded")
    except Exception as e:
        print(f"Error loading {filename}: {e}")

# ---------------------- DASHBOARD ----------------------

def dashboard():
    print("\n" + "=" * 60)
    print("AI EXAMINATION SEATING ARRANGEMENT SYSTEM")
    print("=" * 60)
    print("Students     :", len(students))
    print("Halls        :", len(halls))
    print("Subjects     :", len(subjects))
    print("Rooms        :", len(rooms))
    print("Invigilators :", len(invigilators))
    print("Attendance   :", len(attendance))
    print("=" * 60)

# ---------------------- CO2 BFS ----------------------

def bfs_find_hall():
    q = deque(halls)
    while q:
        hall = q.popleft()
        if int(hall["Capacity"]) > 0:
            return hall
    return None

# ---------------------- CO3 CSP ----------------------

def arrange_students():
    arranged = []
    remaining = students[:]

    while remaining:
        if not arranged:
            arranged.append(remaining.pop(0))
            continue

        prev_branch = arranged[-1]["Branch"]

        found = False
        for i, stu in enumerate(remaining):
            if stu["Branch"] != prev_branch:
                arranged.append(stu)
                remaining.pop(i)
                found = True
                break

        if not found:
            arranged.append(remaining.pop(0))

    return arranged

# ---------------------- CO5 ----------------------

attendance_probability = {
    "CSE": 95,
    "ECE": 90,
    "EEE": 88,
    "MECH": 85,
    "CIVIL": 82
}

# ---------------------- CO4 + CO6 ----------------------

def generate_seating():
    seating.clear()

    ordered_students = arrange_students()

    hall_index = 0
    seat_no = 1

    if not halls:
        print("No halls loaded.")
        return

    current_hall = halls[hall_index]["HallName"]
    capacity = int(halls[hall_index]["Capacity"])

    for student in ordered_students:

        if seat_no > capacity:
            hall_index += 1

            if hall_index >= len(halls):
                print("Not enough hall capacity.")
                break

            current_hall = halls[hall_index]["HallName"]
            capacity = int(halls[hall_index]["Capacity"])
            seat_no = 1

        probability = attendance_probability.get(
            student["Branch"], 80
        )

        seating.append({
            "Hall": current_hall,
            "Seat": seat_no,
            "HallTicket": student["HallTicket"],
            "Name": student["Name"],
            "Branch": student["Branch"],
            "Year": student["Year"],
            "Section": student["Section"],
            "Attendance": probability
        })

        seat_no += 1

    print("\nSEATING ARRANGEMENT\n")
    print(
        f"{'Hall':<10}{'Seat':<6}{'HT No':<10}"
        f"{'Name':<15}{'Branch':<10}{'Attend%':<10}"
    )
    print("-" * 70)

    for row in seating:
        print(
            f"{row['Hall']:<10}{row['Seat']:<6}"
            f"{row['HallTicket']:<10}{row['Name']:<15}"
            f"{row['Branch']:<10}{row['Attendance']:<10}"
        )

# ---------------------- SEARCH ----------------------

def search_student():
    if not seating:
        print("Generate seating first.")
        return

    ht = input("Enter Hall Ticket: ")

    for row in seating:
        if row["HallTicket"] == ht:
            print("\nStudent Found")
            print("Name :", row["Name"])
            print("Hall :", row["Hall"])
            print("Seat :", row["Seat"])
            print("Branch :", row["Branch"])
            return

    print("Student not found.")

# ---------------------- ATTENDANCE ----------------------

def attendance_analysis():
    present = 0
    absent = 0

    for row in attendance:
        if row["Status"].lower() == "present":
            present += 1
        else:
            absent += 1

    total = present + absent

    print("\nATTENDANCE ANALYSIS")
    print("-" * 30)
    print("Present :", present)
    print("Absent  :", absent)

    if total > 0:
        print("Percentage :", round((present / total) * 100, 2), "%")

# ---------------------- INVIGILATORS ----------------------

def invigilator_report():
    print("\nINVIGILATOR ALLOCATION")
    print("-" * 40)

    for i, hall in enumerate(halls):
        if i < len(invigilators):
            print(
                hall["HallName"],
                "->",
                invigilators[i]["Name"]
            )

# ---------------------- EXPORT ----------------------

def export_reports():
    if not seating:
        print("Generate seating first.")
        return

    with open("seating_report.csv", "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow([
            "Hall", "Seat", "HallTicket",
            "Name", "Branch",
            "Year", "Section",
            "Attendance"
        ])

        for row in seating:
            writer.writerow([
                row["Hall"],
                row["Seat"],
                row["HallTicket"],
                row["Name"],
                row["Branch"],
                row["Year"],
                row["Section"],
                row["Attendance"]
            ])

    print("seating_report.csv generated")

# ---------------------- MENU ----------------------

def menu():
    while True:

        print("\n1. Dashboard")
        print("2. Generate Seating")
        print("3. Search Student")
        print("4. Attendance Analysis")
        print("5. Invigilator Report")
        print("6. Export Report")
        print("7. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            dashboard()

        elif choice == "2":
            generate_seating()

        elif choice == "3":
            search_student()

        elif choice == "4":
            attendance_analysis()

        elif choice == "5":
            invigilator_report()

        elif choice == "6":
            export_reports()

        elif choice == "7":
            print("Project Closed")
            break

        else:
            print("Invalid Choice")

# ---------------------- START ----------------------

load_csv("students.csv", students)
load_csv("halls.csv", halls)
load_csv("subjects.csv", subjects)
load_csv("rooms.csv", rooms)
load_csv("invigilators.csv", invigilators)
load_csv("attendance.csv", attendance)

menu()
