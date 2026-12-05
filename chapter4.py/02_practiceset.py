#program for 7 students mark and display them in shorted manner.

marks = []

m1 = int(input("Enter the mark of student 1: "))
m2 = int(input("Enter the mark of student 2: "))
m3 = int(input("Enter the mark of student 3: "))
m4 = int(input("Enter the mark of student 4: "))
m5 = int(input("Enter the mark of student 5: "))
m6 = int(input("Enter the mark of student 6: "))
m7 = int(input("Enter the mark of student 7: "))

marks.append(m1)
marks.append(m2)
marks.append(m3)
marks.append(m4)
marks.append(m5)
marks.append(m6)
marks.append(m7)
marks.sort()
print(marks)