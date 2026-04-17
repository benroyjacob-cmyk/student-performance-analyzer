import numpy as np
from tabulate import tabulate

names=[]
marks=[]

n=int(input("Enter number of students: "))
for i in range(n):
    name=input("Enter student name: ")
    while True:
        try:
            mark=int(input("Enter marks: "))
            break
        except:
            print("Invalid input, enter a number")
    names.append(name)
    marks.append(mark)

file=open("students.csv","w")
for i in range(len(names)):
    file.write(names[i]+","+str(marks[i])+"\n")
file.close()

names=[]
marks=[]

file=open("students.csv","r")
for line in file:
    data=line.strip().split(",")
    names.append(data[0])
    marks.append(int(data[1]))
file.close()

marks=np.array(marks)

average=np.mean(marks)
highest=np.max(marks)
lowest=np.min(marks)

def get_grade(mark):
    if mark>=90:
        return "A"
    elif mark>=75:
        return "B"
    elif mark>=50:
        return "C"
    else:
        return "Fail"

sorted_index=np.argsort(marks)[::-1]
top_student=names[np.argmax(marks)]
weak_student=names[np.argmin(marks)]

table1=[]
for i in range(len(names)):
    table1.append([names[i],marks[i]])

table2=[]
for i in range(len(names)):
    table2.append([names[i],marks[i],get_grade(marks[i])])

table3=[]
rank=1
for i in sorted_index:
    table3.append([rank,names[i],marks[i]])
    rank+=1

print("\n-----Student Performance Report-----\n")

print(tabulate(table1,headers=["Name","Marks"],tablefmt="fancy_grid"))

print("\nStatistics:")
print("Average:",round(average,2))
print("Highest:",highest)
print("Lowest:",lowest)

print("\nGrades:")
print(tabulate(table2,headers=["Name","Marks","Grade"],tablefmt="fancy_grid"))

print("\nRanking:")
print(tabulate(table3,headers=["Rank","Name","Marks"],tablefmt="fancy_grid"))

print("\nInsights:")
print("Top Student:",top_student)
print("Needs Improvement:",weak_student)

if average>=75:
    print("Class Performance: Good")
else:
    print("Class Performance: Needs Improvement")