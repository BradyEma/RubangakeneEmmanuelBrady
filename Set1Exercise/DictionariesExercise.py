Shoes = {
    "brand": "Nick",
    "color": "black",
    "size": 40
}

# 1
print(Shoes["size"])

# 2
Shoes["brand"] = "Adidas"
print(Shoes)

# 3
Shoes["type"] = "sneakers"
print(Shoes)

# 4
print(Shoes.keys())

# 5
print(Shoes.values())

# 6
if "size" in Shoes:
    print("Key exists")

# 7
for key, value in Shoes.items():
    print(key, ":", value)

# 8
Shoes.pop("color")
print(Shoes)

# 9
Shoes.clear()
print(Shoes)

# 10
student = {
    "name": "Brady",
    "course": "Computer Science"
}

student_copy = student.copy()
print(student_copy)

# 11
students = {
    "student1": {
        "name": "Brady",
        "age": 22
    },
    "student2": {
        "name": "John",
        "age": 21
    }
}

print(students)