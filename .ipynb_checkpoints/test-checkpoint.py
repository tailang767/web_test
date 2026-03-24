from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello from Python Server!</h1>
    <p>スマホから見えています ✅</p>
    """

if __name__ == "__main__":
    # 全端末からアクセスできるようにする設定
    app.run(host="0.0.0.0", port=5000, debug=True)
