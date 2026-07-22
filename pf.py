import os

def signup():
    username = input("Create a username: ")
    password = input("Create a password: ")
    with open("data/users.txt", "a") as file:
        file.write(f"{username},{password}\n")
    print("Account created successfully!\n")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    with open("data/users.txt", "r") as file:
        users = file.readlines()
    for user in users:
        if f"{username},{password}\n" == user:
            print(" Login successful!\n")
            return username
    print(" Invalid login credentials!\n")
    return None

def save_to_file(username, name, education, answers, career_path):
    filename = os.path.join("data", f"{username}_results.txt")
    with open(filename, "a") as file:
        file.write(f"Name: {name}\n")
        file.write(f"Education: {education}\n")
        file.write("Answers:\n")
        for i, ans in enumerate(answers, 1):
            file.write(f"Q{i}: {ans}\n")
        file.write(f"Suggested Career Path: {career_path}\n")
        file.write("-" * 40 + "\n")

def save_merit_to_file(username, name, field, marks_details, merit_score):
    filename = os.path.join("data", f"{username}_merit.txt")
    with open(filename, "a") as file:
        file.write(f"Name: {name}\n")
        file.write(f"Field: {field}\n")
        file.write(f"Marks Details: {marks_details}\n")
        file.write(f"Merit Score: {merit_score:.2f}\n")
        file.write("-" * 40 + "\n")

def view_reports(username):
    filename = os.path.join("data", f"{username}_results.txt")
    if os.path.exists(filename):
        with open(filename, "r") as file:
            print("\n Your Previous Reports:\n")
            print(file.read())
    else:
        print(" No previous reports found!\n")

def view_merit_reports(username):
    filename = os.path.join("data", f"{username}_merit.txt")
    if os.path.exists(filename):
        with open(filename, "r") as file:
            print("\n Your Previous Merit Reports:\n")
            print(file.read())
    else:
        print(" No previous merit reports found!\n")

def feedback(username):
    fb = input(" Any feedback for Career Path Advisor? ")
    with open("data/feedback.txt", "a") as file:
        file.write(f"{username}: {fb}\n")
    print(" Thanks for your feedback!\n")

def merit_calculator(username):
    name = input("Enter Your Name: ")
    field = input("Enter field (Medical/Engineering): ").lower()
    
    if field in ["medical", "med"]:
        print("\nMedical Merit Calculator")
        print("Formula: 50% Inter + 50% MDCAT")
        
        inter_marks = float(input("Enter Inter marks (out of 1100): "))
        mdcat_marks = float(input("Enter MDCAT marks (out of 200): "))
        
        # Convert to percentage and calculate merit
        inter_percentage = (inter_marks / 1100) * 100
        mdcat_percentage = (mdcat_marks / 200) * 100
        
        merit_score = (inter_percentage * 0.5) + (mdcat_percentage * 0.5)
        
        marks_details = f"Inter: {inter_marks}/1100 ({inter_percentage:.2f}%), MDCAT: {mdcat_marks}/200 ({mdcat_percentage:.2f}%)"
        
        print(f"\nYour Medical Merit Score: {merit_score:.2f}%")
        save_merit_to_file(username, name, "Medical", marks_details, merit_score)
        
    elif field in ["engineering", "engg"]:
        print("\nEngineering Merit Calculator")
        print("Formula: 10% Matric + 25% Inter + 65% ECAT")
        
        matric_marks = float(input("Enter Matric marks (out of 1050): "))
        inter_marks = float(input("Enter Inter marks (out of 1100): "))
        ecat_marks = float(input("Enter ECAT marks (out of 400): "))
        
        # Convert to percentage and calculate merit
        matric_percentage = (matric_marks / 1050) * 100
        inter_percentage = (inter_marks / 1100) * 100
        ecat_percentage = (ecat_marks / 400) * 100
        
        merit_score = (matric_percentage * 0.1) + (inter_percentage * 0.25) + (ecat_percentage * 0.65)
        
        marks_details = f"Matric: {matric_marks}/1050 ({matric_percentage:.2f}%), Inter: {inter_marks}/1100 ({inter_percentage:.2f}%), ECAT: {ecat_marks}/400 ({ecat_percentage:.2f}%)"
        
        print(f"\nYour Engineering Merit Score: {merit_score:.2f}%")
        save_merit_to_file(username, name, "Engineering", marks_details, merit_score)
        
    else:
        print("Please choose either Medical or Engineering field.")

def run_test(name, education, username):
    answers = []
    test = input("Wanna do a short test to see your interest in Engineering or Computing field? Yes/No: ").lower()
    if test == "yes":
        q1 = input("1. Do you enjoy solving logical problems? (yes/no): ").lower()
        q2 = input("2. Are you interested in programming and computers? (yes/no): ").lower()
        q3 = input("3. Do you like working with data and numbers? (yes/no): ").lower()
        q4 = input("4. Do you enjoy learning new technologies? (yes/no): ").lower()
        q5 = input("5. Do you prefer working in the medical field? (yes/no): ").lower()

        answers.extend([q1, q2, q3, q4, q5])

        if q1 == "yes":
            if q2 == "yes":
                if q3 == "yes":
                    if q4 == "yes":
                        if q5 == "yes":
                            career = "Bioinformatics or Health-Tech AI"
                        else:
                            career = "Computer Science, Data Science, or Software Engineering"
                    else:
                        career = "Data Entry or Tech Support"
                else:
                    career = "Computer Technician or Web Designer"
            else:
                career = "Research Analyst or Statistician"
        else:
            career = "Non-technical fields like Arts, Management, or Education"

        print(f"\n Suggested Career Path: {career}")
        save_to_file(username, name, education, answers, career)
    else:
        print("Thank you for using Career Path Advisor ✨")

def medical_test(name, education, username):
    answers = []
    test = input("Wanna do a short test to see your interest in the Medical field? Yes/No: ").lower()
    if test == "yes":
        q1 = input("1. Do you enjoy studying biology and human anatomy? (yes/no): ").lower()
        q2 = input("2. Are you interested in helping people and saving lives? (yes/no): ").lower()
        q3 = input("3. Are you comfortable with blood and surgical procedures? (yes/no): ").lower()
        q4 = input("4. Do you have good communication and empathy skills? (yes/no): ").lower()
        q5 = input("5. Would you prefer working in labs, diagnostics, or research? (yes/no): ").lower()

        answers.extend([q1, q2, q3, q4, q5])

        if q1 == "yes":
            if q2 == "yes":
                if q3 == "yes":
                    career = "MBBS (Doctor), Surgeon, or Emergency Medicine"
                elif q5 == "yes":
                    career = "Pathologist, Medical Lab Technologist, or Research Scientist"
                else:
                    career = "Dentist, Pharmacist, or Optometrist"
            elif q4 == "yes":
                career = "Physiotherapist, Psychologist, or Nutritionist"
            else:
                career = "Medical Teacher or Counselor"
        else:
            career = "Other fields like Engineering, Business, or Social Sciences"

        print(f"\n Suggested Career Path: {career}")
        save_to_file(username, name, education, answers, career)
    else:
        print("Thank you for using Career Path Advisor ✨")


print("\n🎓 Welcome to Career Path Advisor 🎓")
while True:
    action = input("Do you want to login or signup? ").lower()
    if action == "signup":
        signup()
    elif action == "login":
        username = login()
        if username:
            break


while True:
    print("\n Menu:")
    print("1. Start Career Test")
    print("2. Merit Calculator")
    print("3. View Previous Reports")
    print("4. View Merit Reports")
    print("5. Give Feedback")
    print("6. Exit")
    choice = input("Choose an option (1-6): ")

    if choice == "1":
        name = input("Enter Your Name: ")
        education = input("Enter your educational background (Engg/Med/Ics): ")

        if education.lower() in ["engg", "engineering", "ics"]:
            uni = input("Want to see top Engineering & Computing Universities of Pakistan? Yes/No: ").lower()
            if uni == "yes":
                print("1. NUST\n2. LUMS\n3. UET\n4. Comsats\n5. Fast\n6. Punjab University\n7. NED\n8. QAU\n9. GIKI\n10. PIEAS")
            run_test(name, education, username)

        elif education.lower() in ["med", "medical"]:
            college = input("Wanna see top Medical Colleges in Pakistan? Yes/No: ").lower()
            if college == "yes":
                print("1. King Edward\n2. Aga Khan\n3. Allama Iqbal Medical College\n4. Fatima Jinnah\n5. CMH\n6. Dow\n7. RMU\n8. QAMC\n9. PMC\n10. Liaquat University")
            medical_test(name, education, username)

        else:
            print("Please choose your educational background from Engg, Med, or Ics only.")

    elif choice == "2":
        merit_calculator(username)

    elif choice == "3":
        view_reports(username)

    elif choice == "4":
        view_merit_reports(username)

    elif choice == "5":
        feedback(username)

    elif choice == "6":
        print("Thank you for using Career Path Advisor! Goodbye!")
        break

    else:
        print(" Invalid option. Please try again.")