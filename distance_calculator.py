import math 

# Input coordinates 
lat1 = float(input("Enter Latitude of Location A: ")) 
lon1 = float(input("Enter Longitude of Location A: ")) 
lat2 = float(input("Enter Latitude of Location B: ")) 
lon2 = float(input("Enter Longitude of Location B: ")) 
unit = input("Enter unit (km or miles): ") 
 
# Convert degrees to radians 
lat1 = lat1 * math.pi / 180 
lon1 = lon1 * math.pi / 180 
lat2 = lat2 * math.pi / 180 
lon2 = lon2 * math.pi / 180 
 
# Haversine calculation 
dlat = lat2 - lat1 
dlon = lon2 - lon1 
a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2 
c = 2 * math.asin(math.sqrt(a)) 
 
# Distance 
if unit == "km": 
    distance = 6371 * c 
else: 
    distance = 3956 * c 
 
print("Distance:", round(distance, 2), unit)