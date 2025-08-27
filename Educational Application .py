print("NAOGAON ENGINEERING COLLAGE".center(140))
def validate_registration():
    reg = input("Enter your registration number: ")
    while not (reg.isdigit() and len(reg) == 10):
        reg = input("Invalid registration number. Please enter again: ")
    return reg

def validate_roll():
    roll = input("Enter your roll: ")
    while not (roll.isdigit() and len(roll) == 6):
        roll = input("Invalid roll number. Please enter again: ")
    return roll

def get_student_info():
    reg = validate_registration()
    roll = validate_roll()
    name = input("Student Name: ")
    return reg, roll, name

def calculate_gpa_and_grades(subjects, level="ssc"):
    total_marks = 0
    total_gpa = 0
    count = 0

    print("\nSubject-wise Results:\n")

    for subject, marks in subjects.items():
        total_marks += marks

        # GPA Calculation Logic
        if subject.lower() == "ict":
            gpa = 5.00 if marks >= 40 else 0
        else:
            if level == "ssc":
                if marks >= 80:
                    gpa = 5.00
                elif marks >= 70:
                    gpa = 4.00
                elif marks >= 60:
                    gpa = 3.5
                elif marks >= 50:
                    gpa = 3.00
                else:
                    gpa = 0
            elif level == "hsc":
                if marks >= 150:
                    gpa = 5.00
                elif marks >= 140:
                    gpa = 4.00
                elif marks >= 120:
                    gpa = 3.5
                elif marks >= 100:
                    gpa = 3.00
                else:
                    gpa = 0

        # Grade Calculation
        if subject.lower() == "ict" or (level == "ssc" and marks >= 80) or (level == "hsc" and marks >= 150):
            grade = "A+"
        elif (level == "ssc" and marks >= 70) or (level == "hsc" and marks >= 140):
            grade = "A"
        elif (level == "ssc" and marks >= 60) or (level == "hsc" and marks >= 120):
            grade = "A-"
        elif (level == "ssc" and marks >= 50) or (level == "hsc" and marks >= 100):
            grade = "B"
        elif (level == "ssc" and marks >= 40) or (level == "hsc" and marks >= 90):
            grade = "C"
        elif marks >= 33:
            grade = "Pass"
        else:
            grade = "Fail"

        print(f"{subject.title():<15} Marks: {marks:<3} GPA: {gpa:.2f} Grade: {grade}")

        total_gpa += gpa
        count += 1

    avg_gpa = total_gpa / count
    print(f"\nTotal Marks: {total_marks}")
    print(f"Average GPA: {avg_gpa:.2f}")
    return avg_gpa


def check_application_status(ssc_gpa, hsc_gpa=None):
    status = input("\nDid you complete your HSC? (yes/no): ").strip().lower()

    if status == "yes":
        if ssc_gpa >= 4.8 and hsc_gpa is not None and hsc_gpa >= 5.0:
            print("\n Your application is approved.")
        else:
            print("\n Your application is not approved.")
    elif status == "no":
        try:
            diploma_cgpa = float(input("Enter your diploma CGPA: "))
            if ssc_gpa >= 4.8 and diploma_cgpa >= 3.0:
                print("\n Your application is approved.")
            else:
                print("\n Your application is not approved.")
        except ValueError:
            print("Invalid input for CGPA.")
    else:
        print("Invalid HSC status input.")

# --------- Main Program ---------

# SSC Section
print("\n" + "Secondary School Certificate".center(140, " ") + "\n")
ssc_reg, ssc_roll, ssc_name = get_student_info()

ssc_subjects = {
    "bangla": 180,
    "english": 185,
    "math": 76,
    "chemistry": 90,
    "physics": 88,
    "biology": 94,
    "higher math": 80,
    "BGS": 97,
    "islamic E": 95,
    "ict": 50,
    "physical E": 100
}

ssc_gpa = calculate_gpa_and_grades(ssc_subjects, level="ssc")

# HSC Section
print("\n" + "Higher Secondary Certificate".center(140, " ") + "\n")
hsc_reg, hsc_roll, hsc_name = get_student_info()

hsc_subjects = {
    "bangla": 185,
    "english": 179,
    "chemistry": 170,
    "physics": 187,
    "biology": 183,
    "higher math": 185,
    "ict": 98
}

hsc_gpa = calculate_gpa_and_grades(hsc_subjects, level="hsc")

# Final Check
check_application_status(ssc_gpa, hsc_gpa)