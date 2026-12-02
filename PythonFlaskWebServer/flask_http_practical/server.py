from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    print(f"\n--- Incoming {request.method} request ---")
    print(f"URL: {request.url}")
    print(f"Headers:\n{request.headers}")

    if request.method == "GET":
        print(f"Query parameters: {request.args.to_dict()}")
        return "Hello from the Flask server (GET)!"

    json_data = request.get_json(silent=True)
    form_data = request.form.to_dict()
    print(f"JSON data: {json_data}")
    print(f"Form data: {form_data}")

    received_data = json_data if json_data is not None else form_data
    return jsonify({
        "message": "Hello from the Flask server (POST)!",
        "received_data": received_data,
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
