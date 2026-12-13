from flask import Flask, request

app = Flask(__name__)

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    age = data["age"]

    if age >= 18:
        return {"message": "Registration successful"}, 200

    return {"message": "Not eligible"}, 400

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)