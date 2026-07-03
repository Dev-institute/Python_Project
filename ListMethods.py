
nameList=["shiva","rahul","Raaj","Rohan","Vivek","Rushi"]
print("Name list \n",nameList)

#'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 
#'pop', 'remove', 'reverse', 'sort'
actorList=[]
actorList.append('Salman Khan')
actorList.append('Shah rukh Khan')
actorList.append('Amir Khan')
actorList.append('Akshay Kumar')
print("This is ActorList \n",actorList)


#nameList.clear()
#print(nameList)

print(actorList.count('Amir Khan'))

nameList.extend(actorList)
print(nameList)
print(actorList.index('Amir Khan'))
#print(actorList.pop())
actorList.remove('Shah rukh Khan')
print(actorList)
actorList.reverse()
print(actorList)




nums=[1,2,3,4,5,6,7,8]
nums.append(9)
nums.append(10)
print("Real Number List \n",nums)
nums.reverse()
print("Reverse Number List \n",nums)


nums=[20,50,40,10,30,70,90,80,100]
print("Real Numbers -: ",nums)
nums.sort()
print("Sorted Numbers-: ",nums)
nums.reverse()
print("Reverse Decending Nums -: ",nums)
nameList=["shiva","rahul","Raaj","Rohan","Vivek","Rushi"]
print("Real Name List -: ",nameList)
nameList.insert(3,"Mohan")
print("New Name Inserted -: ",nameList)

# Extend Method
num1=[1,2,3,4,5]
num2=[6,7,8,9,10]
num1.extend(num2)
print(num1)

