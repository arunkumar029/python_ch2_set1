marks = int(input("Enter marks: "))
attendance = float(input("Enter attendance percentage: "))

if marks >= 85 and attendance >= 75:
    print("Eligible for Scholarship")
else:
    print("Not Eligible for Scholarship")