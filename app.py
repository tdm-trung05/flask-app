from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Hello CI/CD - Flask App</h1><p>Deploy tu dong tu GitHub len Render.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
