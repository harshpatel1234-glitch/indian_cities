# India Cities Fetcher (Using API)

## 📌 Description
This project fetches **all cities of India** using a public API and saves them into a CSV file.  
The script sends a POST request to an API endpoint, retrieves the list of cities, and stores them in `india_cities.csv`.

This task is created as per the instruction:  
**“Build a function which returns all cities of India and saves in a .csv (USE API).”**

---

## 🧠 How It Works
1. The script calls the API:  
   `https://countriesnow.space/api/v0.1/countries/cities`
2. Sends a JSON payload:  
   ```json
   { "country": "India" }
