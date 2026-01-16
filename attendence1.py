def eligibility(classes_held, classes_attended):
    attendance = (classes_attended / classes_held) * 100
    return attendance

if __name__ == "__main__":
    classes_held = int(input("Enter number of classes held: "))
    classes_attended = int(input("Enter number of classes attended: "))

    attendance = eligibility(classes_held, classes_attended)

    print("Attendance Percentage:", attendance, "%")

    if attendance >= 75:
        print("Eligible")
    else:
        print("Not Eligible")
        
        
