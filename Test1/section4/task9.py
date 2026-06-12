set1 = {"Python", "Java", "C", "Python", "Java"}
set2 = {"Python", "C++", "JavaScript"}

print(set1)
print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)

cities = ("Mumbai", "Pune", "Delhi", "Mumbai", "Chennai")

print("Count:", cities.count("Mumbai"))
print("Index:", cities.index("Pune"))
print("Delhi" in cities)

try:
    cities[0] = "Nagpur"
except TypeError:
    print("Tuple cannot be modified")
