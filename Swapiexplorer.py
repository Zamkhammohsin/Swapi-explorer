import requests
response = requests.get("https://swapi.dev/api/people/1/")
data = response.json()

print("name:", data["name"])
print("Height:", data["height"])
print("Mass:", data["mass"])
print("Hair Color:", data["hair_color"])
print("Homeworld:", data["homeworld"])