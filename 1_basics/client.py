# This is the frontend (It makes an API call to fetch data from the backend file[app.py])
# requests to make the API call
import requests

# Taking the city name as input
city = input("Enter city name: ")

# Making the API call
response = requests.get("http://127.0.0.1:5000/weather", params={"city": city})

# If data is fetched, we are printing the data or printing an error
if response.status_code == 200:
    data = response.json()
    print(f"Weather in {data['city']}:")
    print(f"Temperature: {data['temp']}°C")
    print(f"Condition: {data['condition']}")
else:
    print("City not found or error occurred.")
