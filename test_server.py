import requests

try:
    print("Testing Flask server at http://127.0.0.1:5000")
    response = requests.get("http://127.0.0.1:5000")
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {response.headers}")
    if response.status_code == 500:
        print("\n500 Error Response:")
        print(response.text[:1000])  # First 1000 chars
    else:
        print("\nSuccess! Page loaded.")
except Exception as e:
    print(f"Error: {e}")
