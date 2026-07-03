
print('Collection Data with List ')


name="anuj"
namelist=['Anuj','ramesh','amey','sahil','raaj','shubham','shivkumar']

print('Single name -: ',name)
print('Name list -: ',namelist)

# datatype of nameList
print('DataType of NameList-: ',type(namelist))

# Input Work List
namelist1=list(input("Add Names -: "))

print("New Name List \n",namelist1)

#'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 
#'pop', 'remove', 'reverse', 'sort'
print('Methods of list \n',dir(namelist))


namelist=['Anuj','tanmay','ramesh','shivkumar','amey','sahil','raaj','shubham']

# Function as Max
print('Maximum in NameList -: ',max(namelist))
print('Minimum in NameList -: ',min(namelist))


