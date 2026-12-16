print("\t\t CONDITIONAL BRANCHES")
print("\nEnter the marks")
m1=int(input("Software Engineering:"))
m2=int(input("Cloud Computing:"))
m3=int(input("Java:"))
m4=int(input("OOAD:"))
total=m1+m2+m3+m4
percentage=total/4
if percentage>=90:
    grade="A"
elif percentage>=70:
    grade="B"
elif percentage>=50:
    grade="C"
else:
    grade="Fail"
print("Total:",total)
print("Percentage:",percentage)
print("Grade:",grade)
