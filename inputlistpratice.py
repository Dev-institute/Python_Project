("--------------Cars data--------------")

car_name=[]
car_model=[]
car_id=[]
car_price=[]
car_company=[]

car_name1=input("enter the name of car ")
car_name2=input("enter the name of car ")
car_name3=input("enter the name of car ")
car_name4=input("enter the name of car ")

car_model1=input('enter model name ')
car_model2=input('enter model name ')
car_model3=input('enter model name ')
car_model4=input('enter model name ')

car_id1=int(input("enter id no "))
car_id2=int(input("enter id no "))
car_id3=int(input("enter id no "))
car_id4=int(input("enter id no "))

car_price1=int(input('enter price   '))
car_price2=int(input('enter price   '))
car_price3=int(input('enter price   '))
car_price4=int(input('enter price   '))


car_name.append(car_name1)
car_name.append(car_name2)
car_name.append(car_name3)
car_name.append(car_name4)


car_model.append(car_model1)
car_model.append(car_model2)
car_model.append(car_model3)
car_model.append(car_model4)


car_id.append(car_id1)
car_id.append(car_id2)
car_id.append(car_id3)
car_id.append(car_id4)

car_price.append(car_price1)
car_price.append(car_price2)
car_price.append(car_price3)
car_price.append(car_price4)

print("car name by input \n ",car_name)
print('car model by input\n',car_model)
print('car id by input\n',car_id)
print('car price by input\n',car_price)


car_name.extend(car_model)
car_name.extend(car_id)
car_name.extend(car_price)

print('all input values are :- ',car_name)

car_name.reverse()
print('all input values are :- ',car_name)

car_id.clear()
print("the car id is as follows ",car_id)
print(car_price.count(34))
print("car price is as = ",car_price)





















