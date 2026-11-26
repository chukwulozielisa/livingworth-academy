from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Livingworth Academy</h1>
    <h2>My name is Lisa</h2>
    <p>This is my first Docker deployment.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
