cities = ["Delhi", "Mumbai", "Chennai", "Kolkata", "Pune", "Jaipur", "Surat", "Bhopal"]
 
print("First 4 cities:", cities[:4])
print("Last 4 cities:", cities[4:])
 
cities.append("Hyderabad")
print("After adding city:", cities)
 
cities.remove("Delhi")
print("After removing first city:", cities)
 
city_tuple = tuple(cities)
print("Converted to tuple:", city_tuple)