# 1
beverages = set(("Tea", "Coffee", "Juice"))
print(beverages)

# 2
beverages.update(["Milk", "Soda"])
print(beverages)

# 3
mySet = {"oven", "kettle", "microwave", "refrigerator"}

if "microwave" in mySet:
    print("Microwave is present")

# 4
mySet.remove("kettle")
print(mySet)

# 5
for item in mySet:
    print(item)

# 6
set_items = {"Pen", "Book", "Desk", "Bag"}
list_items = ["Chair", "Bottle"]

set_items.update(list_items)
print(set_items)

# 7
ages = {20, 21, 22}
names = {"Brady", "John"}

combined = ages.union(names)
print(combined)