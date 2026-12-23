#Perform CRUD operations using Python lists and dictionaries.

list = [1, 2, 3, 4, 5]
dict = {"Name": "Shravani", "Age": 21, "City": "Pune"}

#create
list.append(6)
dict["Email"] = "shravani@example.com"
print(list)
print(dict)

#read
print(list[2])
print(dict.get("Name"))

#update
list[3] = 8
dict["City"] = " yavatmal"

#delete
list.remove(3)
del dict["Age"]

print(list)
print(dict)
