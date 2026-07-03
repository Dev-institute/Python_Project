
subjects=[]
marks=[]
print("Subject List -: ",subjects)
print("Marks List-: ",marks)



physics=input("Enter Your Subject name-: ")
chemistry=input("Enter Your Subject name-: ")
math=input("Enter Your Subject name-: ")

mark_physics=int(input("Enter Your Physics Marks-: "))
mark_chemistry=int(input("Enter Your Chemistry Marks-: "))
mark_math=int(input("Enter Your Math Marks-: "))

subjects.append(physics)
subjects.append(chemistry)
subjects.append(math)
subjects.append(mark_physics)
subjects.append(mark_chemistry)
subjects.append(mark_math)
print("All SubjectList By Input \n",subjects)


marks.append(mark_physics)
marks.append(mark_chemistry)
marks.append(mark_math)

print("My Mark List \n",marks)

subjects.extend(marks)
print(subjects)





