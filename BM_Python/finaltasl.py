# Simple Student Marks Program
marks = []

for i in range(3):
    marks.append(int(input("Enter mark: ")))

print("Total:", sum(marks))
print("Average:", sum(marks)/len(marks))
