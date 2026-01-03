from flask import Flask

app = Flask(__name__)

# Define a route for GET requests at "/"
@app.route("/", methods=["GET"])
def home():
    return "Hello world"

# Run the app on port 8080
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
