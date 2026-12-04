from flask import Flask, render_template
from monitor import get_monitoring_data

app = Flask(__name__)

@app.route("/")
def home():
    devices = get_monitoring_data()
    return render_template("index.html", devices=devices)

if __name__ == "__main__":
    app.run(debug=True)