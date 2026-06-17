# part 1
# List Exercises
names = ["Brady", "John", "Sarah", "Mark", "Alice"]
print(names[1])

# 2
names[0] = "Peter"
print(names)

# 3
names.append("James")
print(names)

# 4
names.insert(2, "Bathel")
print(names)

# 5
names.pop(3)
print(names)

# 6
print(names[-1])

# 7
items = ["A", "B", "C", "D", "E", "F", "G"]
print(items[2:5])

# 8
countries = ["Uganda", "Kenya", "Tanzania", "Rwanda"]
countries_copy = countries.copy()
print(countries_copy)

# 9
for country in countries:
    print(country)

# 10
animals = ["cat", "dog", "zebra", "lion", "antelope"]

animals.sort()
print("Ascending:", animals)

animals.sort(reverse=True)
print("Descending:", animals)

# 11
for animal in animals:
    if "a" in animal:
        print(animal)
        

# 12
first_names = ["Brady", "John"]
second_names = ["Emmanuel", "Smith"]

full_names = first_names + second_names
print(full_names)
print("\n")
