from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():

    username = request.args.get("username", "Guest")
    gender = request.args.get("gender", "")
    address = request.args.get("address", "")
    phone = request.args.get("phone", "")
    
    return render_template(
        "home.html",
        username=username,
        gender=gender,
        address=address,
        phone=phone
    )

@app.route("/status")
def status():
    return "running"

if __name__ == "__main__":
    app.run(debug=True, port=5001)
