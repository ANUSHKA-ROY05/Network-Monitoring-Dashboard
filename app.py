from flask import Flask

# Create Flask application
app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Network Monitor Dashboard is running!"

# Run application
if __name__ == "__main__":
    app.run(debug=True)