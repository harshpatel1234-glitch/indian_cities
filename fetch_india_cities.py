import requests
import csv

def get_indian_cities():
    url = "https://countriesnow.space/api/v0.1/countries/cities"
    payload = {"country": "India"}

    response = requests.post(url, json=payload)
    data = response.json()

    # API returns: {"data": [city names]}
    cities = data.get("data", [])
    return cities


def save_to_csv(cities, filename="india_cities.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["city"])   # header
        for city in cities:
            writer.writerow([city])

    print(f"Saved {len(cities)} cities to {filename}")


def main():
    print("Fetching cities from API...")
    cities = get_indian_cities()

    print(f"Total cities fetched: {len(cities)}")
    save_to_csv(cities)


if __name__ == "__main__":
    main()
