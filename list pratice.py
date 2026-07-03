#  empty_list

car=[]
car.append('mercedes')
car.append('suzuki')
car.append("audi")
car.append("Bmw")
car.append('bentley')

print('the car comapny list is =',car)

print(car.index('audi'))
print(car.count("Bmw"))
car.remove('Bmw')

car.insert(2,'ferrari')
car.reverse()
print('the car company is as follows :- ',car)

car.sort()
car.reverse()
print('the car company is as follows :- ',car)
car.clear()
print('the car company is as follows :- ',car)



#non empty list
city=['hyderabad','lucknow',"varanasi",'nanded','mumbai']

print(city)
print(city.index('lucknow'))

city.remove('mumbai')
print(city.count("nanded"))
city.insert(2,'pune')
city.reverse()
print('the cities in india are :- ',city)

city.sort()
city.reverse()
print('the citiesin india are :- ',city)
city.clear()
print('the cities in india are:- ',city)


















