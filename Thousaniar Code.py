import json
import tkinter as tk
from tkinter import messagebox
def read_data():
        try:
            with open("student_data.json", "r") as f:
               data = json.load(f)
               return data
        except:
            print("File not found")
            return {}

def write_data(data):
    with open("student_data.json", "w") as f:
        json.dump(data , f, indent=4)

def update_level():
    data = read_data()
    for student in data["students"]:
        if student["points"]>=750:
            student["level"]=3
        elif student["points"]>=500:
            student["level"]=2
        elif student["points"]>=250:
            student["level"]=1
        else:
            student["level"]=0
    write_data(data)
    return True

def assign_badges():
    data = read_data()
    for student in data["students"]:
        if student["points"]>=750 :
            student["badges"]="diamond rank"
            print(f'student badge is {student["badges"]}')
        elif student["points"]>=500 :
            student["badges"] = "gold rank"
            print(f'student badge is {student["badges"]}')
        elif student["points"]>=300 :
            student["badges"] = "silver rank"
            print(f'student badge is {student["badges"]}')
        elif student["points"] >=200 :
            student["badges"] = "bronze rank"
            print(f'student badge is {student["badges"]}')
        elif student["points"] >=100 :
            student["badges"] = "plastic rank"
            print(f'student badge is {student["badges"]}')
        else:
            student["badges"] = "unranked"
    write_data(data)

def mark_attendance(student_id,no_Lectures_attended,no_Lectures_notattended):
    data = read_data()
    for student in data["students"]:
        if student["id"]==student_id :
            student["points"]+=(no_Lectures_attended *20) - (no_Lectures_notattended * 10)
            write_data(data)
            update_level()
            assign_badges()
            return {"student_id": student_id, "points": student["points"]}
    print("student not found")
    return False
def add_quiz_score(student_id,quiz_score):
    data = read_data()
    for student in data["students"]:
        if student["id"]==student_id :
            student["points"] += quiz_score*3
            write_data(data)
            update_level()
            assign_badges()
            return {"student_id": student_id, "points": student["points"]}
    print("student not found")
    return False
def add_assignment(student_id,assignment_score):
    data = read_data()
    for student in data["students"]:
        if student["id"]==student_id :
            student["points"] += assignment_score*2
            write_data(data)
            update_level()
            assign_badges()
            return {"student_id": student_id, "points": student["points"]}
    print("student not found")
    return False
def add_student(student_id, name, phone, skills):
    data = read_data()
    for student in data["students"]:
        if student["id"] == student_id:
            print("student already exists")
            return False
    new_student = {
        "name": name,
        "id": student_id,
        "phone": phone,
        "points": 0,
        "skills": [skills],
        "level": "no level",
        "bages": "unranked"
    }
    data["students"].append(new_student)
    write_data(data)
    print("student added successfully")
    return True
def search_student(student_id):
    data = read_data()
    for student in data["students"]:
        if student["id"] == student_id:
            return student
    print("student not found")
    return None

def calculate_points(student_id):
    data = read_data()
    for student in data["students"]:
        if student["id"]==student_id :
            print("student points",student["points"])
            return  True
    return "student not found"
def update_student_info(student_id, key, new_value):
    data = read_data()
    for student in data["students"]:
        if student["id"] == student_id:
            student[key] = new_value
            write_data(data)
            return True
    print("student not found")
    return False
def add_skill(student_id, skill_name):
    data = read_data()
    for student in data["students"]:
        if student["id"] == student_id:
            if "skills" not in student:
                student["skills"] = []
            student["skills"].append(skill_name)
            write_data(data)
            return True
    print("student not found")
    return False
def request_help(requester_id, helper_id, skill_name):
    data = read_data()
    requester = None
    helper = None
    for student in data["students"]:
        if student["id"] == requester_id:
            requester = student
        if student["id"] == helper_id:
            helper = student
    if requester == None or helper == None:
        print("student not found")
        return False
    if "skills" not in helper or skill_name not in helper["skills"]:
        print("helper does not have this skill")
        return False
    requester["points"] -= 25
    helper["points"] += 100
    write_data(data)
    return (requester, helper)

def remove_student(student_id):
    data = read_data()
    for student in data["students"]:
        if student["id"] == student_id:
            data["students"].remove(student)
            write_data(data)
            print("student removed successfully")
            return True
    print("student not found")
    return False
def display_statics():
    data = read_data()
    students = data["students"]
    total_students = len(students)
    max_points = students[0]["points"]
    min_points = students[0]["points"]
    for student in students:
        points = student["points"]
        if points > max_points:
            max_points = points
        if points < min_points:
            min_points = points
    print(f"Total students: {total_students}")
    print(f"Highest points: {max_points}")
    print(f"Lowest points: {min_points}")
winner_points= 1000
def export_winner():
    data = read_data()
    for student in data["students"]:
        if student["points"] >= winner_points:
            return student
def reset_game():
    data = read_data()
    for student in data["students"]:
        student["points"] = 0
        student["level"] = 0
        student["bages"] = "unranked"
    write_data(data)
    print("game reset")
def announce_winner(winner):
    print("winner announcement")
    print("student name:", winner["name"])
    print("student ID:", winner["id"])
    print("reached", winner["points"], "points!")
    reset_game()
def leaderboard():
    data = read_data()
    students = data["students"]
    print("leaderboard:")
    board = []
    for i in range(len(students)):
        max_points = -1
        top_student = None
        for student in students:
            if student not in board and student["points"] > max_points:
                    max_points = student["points"]
                    top_student = student
        print(top_student["name"], "-", top_student["points"])
        board.append(top_student)
def main_menu():
    while True:
        print("Student Points Game")
        print("1. Mark attendance")
        print("2. Add quiz score")
        print("3. Add assignment score")
        print("4. Add skill to student")
        print("5. Request help between students")
        print("6. Show leaderboard")
        print("7. Search student")
        print("8. Add new student")
        print("9. Remove student")
        print("10. Show statistics")
        print("11. Calculate points")
        print("0. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            sid = int(input("Student ID: "))
            attended = int(input("Lectures attended: "))
            not_attended = int(input("Lectures not attended: "))
            mark_attendance(sid, attended, not_attended)
        elif choice == "2":
            sid = int(input("Student ID: "))
            score = int(input("Quiz score: "))
            add_quiz_score(sid, score)
        elif choice == "3":
            sid = int(input("Student ID: "))
            score = int(input("Assignment score: "))
            add_assignment(sid, score)
        elif choice == "4":
            sid = int(input("Student ID: "))
            skill = input("Skill name: ")
            add_skill(sid, skill)
        elif choice == "5":
            requester = int(input("Student ID requester: "))
            helper = int(input("Student ID helper: "))
            skill = input("Skill needed: ")
            request_help(requester, helper, skill)
            print("done")
        elif choice == "6":
            leaderboard()
        elif choice == "7":
            sid = int(input("Student ID: "))
            student = search_student(sid)
            if student:
                print(student)
        elif choice == "8":
            sid = int(input("Student ID: "))
            name = input("Name: ")
            phone = input("Phone: ")
            skill = input("Skill: ")
            add_student(sid, name, phone, skill)
        elif choice == "9":
            sid = int(input("Student ID: "))
            remove_student(sid)
        elif choice == "10":
            display_statics()
        elif choice == "11":
            sid = int(input("Student ID: "))
            calculate_points(sid)
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice, try again")
        winner= export_winner()
        if winner:
           announce_winner(winner)
root = tk.Tk()
root.title("Student Points Game")
root.geometry("450x650")

def label_entry(text):
    tk.Label(root, text=text).pack()
    e = tk.Entry(root)
    e.pack()
    return e
entry_id = label_entry("Student ID")
entry_name = label_entry("Name")
entry_phone = label_entry("Phone")
entry_skill = label_entry("Skill")

entry_v1 = label_entry("Value 1 (Score / Attended)")
entry_v2 = label_entry("Value 2 (Not Attended)")

entry_helper = label_entry("Helper ID (Request Help)")

def gui_add_student():
    try:
        ok = add_student(
            int(entry_id.get()),
            entry_name.get(),
            entry_phone.get(),
            entry_skill.get()
        )
        if ok:
            messagebox.showinfo("Success", "Student Added")
        else:
            messagebox.showerror("Error", "Student Already Exists")
    except:
        messagebox.showerror("Error", "Invalid Input")

def gui_attendance():
    try:
        res = mark_attendance(
            int(entry_id.get()),
            int(entry_v1.get()),
            int(entry_v2.get())
        )
        messagebox.showinfo("Done", f"Updated Points: {res['points']}")
    except:
        messagebox.showerror("Error", "Invalid Input")

def gui_quiz():
    try:
        res = add_quiz_score(int(entry_id.get()), int(entry_v1.get()))
        messagebox.showinfo("Done", f"Updated Points: {res['points']}")
    except:
        messagebox.showerror("Error", "Invalid Input")

def gui_assignment():
    try:
        res = add_assignment(int(entry_id.get()), int(entry_v1.get()))
        messagebox.showinfo("Done", f"Updated Points: {res['points']}")
    except:
        messagebox.showerror("Error", "Invalid Input")

def gui_add_skill():
    try:
        ok = add_skill(int(entry_id.get()), entry_skill.get())
        if ok:
            messagebox.showinfo("Done", "Skill Added")
        else:
            messagebox.showerror("Error", "Student Not Found")
    except:
        messagebox.showerror("Error", "Invalid Input")

def gui_request_help():
    try:
        requester, helper = request_help(
            int(entry_id.get()),
            int(entry_helper.get()),
            entry_skill.get()
        )
        messagebox.showinfo(
            "Done",
            f"{helper['name']} helped {requester['name']}"
        )
    except:
        messagebox.showerror("Error", "Request Failed")

def gui_search():
    try:
        s = search_student(int(entry_id.get()))
        if s:
            messagebox.showinfo("Student Info", str(s))
        else:
            messagebox.showerror("Error", "Not Found")
    except:
        messagebox.showerror("Error", "Invalid ID")

def gui_leaderboard():
    data = read_data()
    students = sorted(data["students"], key=lambda x: x["points"], reverse=True)
    text = ""
    for s in students:
        text += f"{s['name']} : {s['points']}\n"
    messagebox.showinfo("Leaderboard", text)

def gui_statistics():
    data = read_data()
    points = [s["points"] for s in data["students"]]
    if points:
        messagebox.showinfo(
            "Statistics",
            f"Total Students: {len(points)}\nHighest Points: {max(points)}\nLowest Points: {min(points)}"
        )

def gui_remove_student():
    try:
        ok = remove_student(int(entry_id.get()))
        if ok:
            messagebox.showinfo("Done", "Student Removed")
        else:
            messagebox.showerror("Error", "Student Not Found")
    except:
        messagebox.showerror("Error", "Invalid ID")

tk.Button(root, text="Add Student", command=gui_add_student).pack(pady=3)
tk.Button(root, text="Mark Attendance", command=gui_attendance).pack(pady=3)
tk.Button(root, text="Add Quiz Score", command=gui_quiz).pack(pady=3)
tk.Button(root, text="Add Assignment Score", command=gui_assignment).pack(pady=3)
tk.Button(root, text="Add Skill", command=gui_add_skill).pack(pady=3)
tk.Button(root, text="Request Help", command=gui_request_help).pack(pady=3)
tk.Button(root, text="Search Student", command=gui_search).pack(pady=3)
tk.Button(root, text="Show Leaderboard", command=gui_leaderboard).pack(pady=3)
tk.Button(root, text="Show Statistics", command=gui_statistics).pack(pady=3)
tk.Button(root, text="Remove Student", command=gui_remove_student).pack(pady=3)

root.mainloop()