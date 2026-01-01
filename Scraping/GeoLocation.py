from geopy.geocoders import Nominatim

locator = Nominatim(user_agent="myGeocoder")
location = locator.geocode("Champ de Mars, Paris, France")
print("Latitude = {}, Longitude = {}".format(location.latitude, location.longitude))
print(location.raw, location.point, location.longitude, location.latitude, location.altitude, location.address)
location2 = locator.geocode("IIT Madras")
print(location2.raw, location2.point, location2.longitude, location2.latitude, location2.altitude, location2.address)
