
import requests

# Website URL
url = "https://www.google.com"

print("===== APPLICATION HEALTH CHECKER =====")

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print("Application Status: UP")
        print("HTTP Status Code:", response.status_code)
    else:
        print("Application Status: DOWN")
        print("HTTP Status Code:", response.status_code)

except requests.exceptions.RequestException:
    print("Application Status: DOWN")
    print("Error: Application is not responding.")

print("===== HEALTH CHECK COMPLETED =====")
