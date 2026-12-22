from flask import Flask

app = Flask(__name__)

@app.route("/")  # runs when someone visits the home page
def home():
    return "Help Desk is running"

if __name__ == "__main__":
    app.run(debug=True)  # turn debug off before deploying