"""
fullinfo={
       "id":101,
       "name":"Anuj Singh",
        "Class":"12th",
        "Subjects":["Physics","Chemistry","Math","Biology","Computer Science"],
        "marks":(99,84,90,85,87),
        "address":"Bhausar Chowk Nanded 431602",
        "Contact_No": 9856324125
}



print("---------- Main Dictionary ------\n",fullinfo)
#print(type(fullinfo))
#print(dir(fullinfo))
#Change Value
fullinfo["name"]="Anuj Anil Singh"
print("---------- Name Change Dictionary ------\n",fullinfo)
                        
print("---------- Only Keys  Dictionary ------\n",fullinfo.keys())
print("---------- Only Values Dictionary ------\n",fullinfo.values())
print("---------- Only Subjects Dictionary ------\n",fullinfo["Subjects"]) 
"""

college_info={
         "c_name":"MGM CollegeOf CS&IT",
         'c_add':"Namaskar Chowk Nanded",
         'branches':['BCA',"BBA","BCS","B.Tech"],
         'teacher_Info':{
             'name':'Shree',
             'age':36,
             'experience':'12Years',
             'salary':45000
             },       
          'student_Info':{
              'name':'Anuj Singh',
              'branch':'B.Tech',
              'running_Year':'2nd Year',
              'subject':['math','CS',"HTML"]
          }      


}

#print(college_info)

print('College Related Studend Branch-: ',college_info['student_Info']['branch'])
#print('College Teacher Experience-: ',college_info['teacher_Info']['experience'])
#college_info.update({'owner':'Kamal Kishor Kadam'})
#print(college_info)
print(college_info['student_Info'])

print(len(college_info['teacher_Info']))


