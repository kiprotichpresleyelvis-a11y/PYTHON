# Python dictionary
person= {
    "firstname" : "John",
    "lastname" : "Doe",
    "age"       :  22,
    "salary"    :  44000,
    "favourite colors" : [ "blue", "green"]
}

print(person)

# Accessing key-value 
print(person ["firstname"])
print(person ["lastname"])
print(person ["salary"])

# update key value pairs    
person["age"]=34
print(person)

# update the firstname
person["firstname"]= "Elvis"
print(person)

person["lastname"]= "Kiprotich"
print(person)

# adding a new key value pair
person["passport"] = "P0667621500"
print(person)

# delete the salary 
del person["salary"]
print(person)

# delete first name 
del person[ "firstname"]
print(person)