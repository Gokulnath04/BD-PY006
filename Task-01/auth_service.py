from flask import Flask, render_template, request, session, redirect
import psycopg2
import requests

app = Flask(__name__)
app.secret_key = "supersecret"

SERVICE_URL = "http://127.0.0.1:5001"

# ---- DB Check ----
def check_user(username, password):
    try:
        conn = psycopg2.connect(
            dbname="postgres",   
            user="postgres",     
            password="12345",    
            host="localhost",
            port="5432"
        )
        cur = conn.cursor()
        
        cur.execute("SELECT username, gender, address, phone_number FROM users WHERE username=%s AND password=%s", (username, password))
        user = cur.fetchone()
        cur.close()
        conn.close()
        return user  
    except Exception as e:
        print("DB error:", e)
        return None

def is_service_running():
    try:
        r = requests.get(f"{SERVICE_URL}/status", timeout=1)
        return r.text == "running"
    except:
        return False

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = check_user(username, password)
        if user:
            uname, gender, address, phone = user
            if is_service_running():
                session["logged_in"] = True
                return redirect(f"{SERVICE_URL}/?username={uname}&gender={gender}&address={address}&phone={phone}")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
