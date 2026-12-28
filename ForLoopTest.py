
nums = (1,2,3,4,5,6,7,8,9)
names=["Anuj","Vijay","Vishal","Harshad"]

print(nums)

for list in nums:
    print(list)


print("------- All Names in Single line -------\n",names)


for namelist in names:
    print(namelist)
else:
    print("Loop Is Completed ")

for namelist1 in names:
    if(names=="Anuj"):
        print("Yes We Found here ")
    else:
        print("No We Not Found Here")
    print(namelist1)    

dict = {"rollNo":1,
        "name":"Anuj",
        "subjects":["physics","chemistry","maths"],
        "marks":(88,98,95,96)
        }


setTest ={1,"Anuj","Nanded","B.Tech"}

print("---- My Information In Dictionary ------\n",dict)
print("---- My Information In Set ------\n",setTest)

for myInfo in dict:
    print(myInfo)
else:
    print("Dictionary Key Found Only ")

for myData in setTest:
    print(myData)
else:
    print("-- Set Data Completed ")    