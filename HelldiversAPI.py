import requests

print("Helldivers 2: Planets Status")

id = input("enter a planet ID: ")

url = "https://www.helldiversstats.com/api/v1/war/801"

response = requests.get(url, params={"planetID": id}, timeout=10)

if response.status_code == 200:
	print("Code 200")
	data = response.json()

	for planet in data["planets"]:
		print("Planet:", planet["planetName"])
		print("Sector:", planet["sectorName"])
		print("Health:", planet["maxHealth"])
		print("Faction ID:", planet["initialOwner"])

	if not data["planets"]:
		print("Planet not found")

elif response.status_code == 400:
	print("Error Code: 400")
	print("Invalid ID")

else:
	print("Error: ", response.status_code)