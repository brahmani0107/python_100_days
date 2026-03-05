cities = {"tokyo", "madrid", "berlin", "delhi"}
cities2 = {"tokyo", "seoul", "kabul", "madrid"}
cities7 = {"nagpur"}
cities8 = {"tokyo"}

cities3 = cities.union(cities2)
print(cities3)

cities4 = cities.intersection(cities2)
print(cities4)

cities5 = cities.symmetric_difference(cities2)
print(cities5)


print(cities.isdisjoint(cities2))
print(cities.isdisjoint(cities7))  # when no element in common

print(cities.issuperset(cities2))
print(cities.issuperset(cities8))

print(cities.issubset(cities2))
print(cities8.issubset(cities))

