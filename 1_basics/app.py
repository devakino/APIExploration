# Backend of the code that handles what to reply to the API call (Only for data retrieval)

# flask for handling all the backend
from flask import Flask, request, jsonify
# For handling the request call
import requests

# It creates the flask application object(__name__ helps the system understand form where to start)
app = Flask(__name__) 

# Credentials and the url from where to fetch the data
API_KEY = "a9c60de61df14806ab582152252509"
BASE_URL = "http://api.weatherapi.com/v1/current.json"

# What happens when the frontend make a call
@app.route('/weather', methods=['GET'])
def get_weather():
    # Getting the input from frontend (Which city is mentioned)
    city = request.args.get('city','').strip()
    # Error if city does not exist 
    if not city:
        return jsonify({"error":"City parameter is required"}), 400
    
    # If city exists, the backend makes a call to the weather api server to get details regarding the mentioned city using the credentials and the url for call
    params = {
        "key": API_KEY,
        "q": city
    }

    # Getting response from the server
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    # If data is retrieved, return the specific required output to the frontend
    if "current" in data:
        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        return jsonify({
            "city": city,
            "temp": temp,
            "condition": condition
        })
    # Or else rerun an error
    else:
        error_msg = data.get("error",{}).get("message","Could not gt weather data.")
        return jsonify({"error": error_msg}), 404
    
if __name__ == '__main__':
    app.run(debug=True)