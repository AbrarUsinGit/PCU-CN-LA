import requests

SERVER_URL = "http://127.0.0.1:5000/"


def show_response(label, response):
    print(f"\n{label}")
    print(f"Status: {response.status_code}")
    print(f"Body: {response.text}")
    print(f"Headers: {response.headers}")


def main():
    try:
        # GET request with a query parameter
        get_response = requests.get(SERVER_URL, params={"course": "Computer Networks"}, timeout=5)
        show_response("--- GET response ---", get_response)

        # POST request containing JSON
        json_response = requests.post(
            SERVER_URL,
            json={"name": "Alice", "age": 30},
            timeout=5,
        )
        show_response("--- POST JSON response ---", json_response)

        # POST request containing form data
        form_response = requests.post(
            SERVER_URL,
            data={"city": "Mumbai", "country": "India"},
            timeout=5,
        )
        show_response("--- POST form response ---", form_response)

    except requests.exceptions.ConnectionError:
        print("Could not connect. Start server.py first, then run client.py.")
    except requests.exceptions.Timeout:
        print("The server did not respond before the request timed out.")


if __name__ == "__main__":
    main()
