# Python lists
cars= ["Honda" ,"Mazda", "Mercedes","Volkswagon","Surf"]

# Show output
print(cars)

# print item at a given index 
# NB: we count from zero index 

print(cars[3])
print(cars[2])

# appending new items
# NB: Adds at the end of list
cars.append ("BMW")
print   (cars)

cars.append("Genesis G90")
print(cars)

# Slicing a list 
print(cars[0:2])
print(cars[1:4])


# inserting item at a given index
cars.insert(2  , "Toyota")
print(cars)

cars.insert(3 , "Volvo XC-60")
print(cars)