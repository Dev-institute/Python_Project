"""""
my_info={
    'name':"anujsingh",
    'class':"12th",
    'adress':"nanded",
    "subject":["physics",'chemistry',"maths"],
    "marks":(98,89,89)

}

print(my_info)
print('only keys',my_info.keys())
print("only values",my_info.values())
my_info["adress"]="bhawsar chowk nanded"
print(my_info["adress"])
my_info.clear()
print(my_info)




car_info={
    "OWNER DETAIL":{
    "NAME":"SURESH MALCHAND GUWAHTI",
    "ADRESS":"NANDED",
    "EMAIL":"SURESH123@gmail.com"
    },
   'car_deatil':{
       "name":['mercedes','audi','bmw'],
       "model":["i34",'i45','g45']
   },
   "EMPLOYEE_DETAIL":{
       "NAME":"SURESH MAHAJAN",
       'AGE':34,
       'ADRESS':"NANDED"
   }      
}
car_info.update({'showroom':"all brands available"})
print(car_info)
print(car_info["car_deatil"]['model'])
print('SHOWROOM DETAILS',car_info['showroom'])
print('TOTAL SUB PARTS OF EMPLOYEE',len(car_info['EMPLOYEE_DETAIL']))


"""
COMPANY_INFO={
      "CAR_COMPANY":{
          "OWNER_NAME":'ANUJ SINGH',
          "TOTAL_CAR_MODELS":['BMW','AUDI','MERCEDES','SWIFT'],
          'ADRESS':"NANDED"
      },
      'PAINT_COMPANY':{
          'OWNER_NAME':"SHAYAM BANSAL",
          "TOTAL_PAINTS_MODELS":['ASIAN PAINTS','BURGER PAINTS','MRF PAINTS'],
          'ADRESS':"NANDED"
      },
      'BOAT_COMPANY':{
            'OWNER_NAME':"SUBEDAR Patil",
            'total_boats':["ship","cruise","ferry"],
            'adress':'nanded'
      }
      }
print(COMPANY_INFO)

print(COMPANY_INFO.keys())
print(COMPANY_INFO['BOAT_COMPANY']['OWNER_NAME'])

COMPANY_INFO['BOAT_COMPANY'].update({"value":"Rs.50k"})
print(COMPANY_INFO['BOAT_COMPANY'])
   
if(COMPANY_INFO['BOAT_COMPANY']['OWNER_NAME']=='SUBEDAR Patil'):
    print('yes he is the owner'),
else:
    print('no he is not the owner')
