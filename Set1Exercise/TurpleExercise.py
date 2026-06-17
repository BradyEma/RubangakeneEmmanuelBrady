# part 2
#tuple exercises
phones = ("samsung", "iphone", "tecno", "redmi")

# 1
print(phones[1])

# 2
print(phones[-2])

# 3
phones_list = list(phones)
phones_list[1] = "itel"
phones = tuple(phones_list)
print(phones)

# 4
phones = phones + ("Huawei",)
print(phones)

# 5
for phone in phones:
    print(phone)

# 6
phones_list = list(phones)
phones_list.pop(0)
phones = tuple(phones_list)
print(phones)

# 7
cities = tuple(("Kampala", "Jinja", "Mbarara", "Gulu", "Mbale"))
print(cities)

# 8
city1, city2, city3, city4, city5 = cities
print(city1, city2, city3, city4, city5)

# 9
print(cities[1:4])

# 10
first = ("Brady",)
second = ("Emmanuel",)

joined = first + second
print(joined)

# 11
colors = ("red", "blue", "green")
print(colors * 3)

# 12
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
print(thistuple.count(8))