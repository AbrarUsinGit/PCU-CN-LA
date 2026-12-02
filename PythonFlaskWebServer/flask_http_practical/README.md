# Flask HTTP Client-Server Practical

## Aim
Create a simple Flask web server and client, then inspect HTTP requests and responses.

## Requirements
Python 3, Flask, and Requests.

Install the libraries:

```powershell
python -m pip install flask requests
```

## Run
Open two terminals in this folder.

1. Start the server:
   ```powershell
   python server.py
   ```
2. In the other terminal, send GET and POST requests:
   ```powershell
   python client.py
   ```

The client sends a GET request with a query parameter, a JSON POST, and a form-data POST. The server prints the method, URL, headers, and parameters or request data. The client prints each response status, body, and headers.

## Observation and analysis
- GET sends query parameters in the URL; the server reads them with `request.args`.
- JSON POST sends a JSON body; Flask parses it with `request.get_json()`.
- Form POST sends form-encoded data; Flask parses it with `request.form`.
- The client displays the HTTP status code, response body, and response headers for each exchange.

## Conclusion
This practical demonstrates HTTP client-server communication and how Flask handles GET and POST requests with query parameters, JSON, and form data.
