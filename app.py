from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "coffee_secret_key"   # required for session

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sakshi_25!Par#12",
    database="coffee_db"
)

cursor = db.cursor(dictionary=True)

# ================= HOME PAGE =================
@app.route("/")
def home():
    return render_template("index.html", user=session.get("user"))

# ================= CONTACT FORM =================
@app.route("/contact", methods=["POST"])
def contact():
    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    sql = "INSERT INTO contact_messages (name, email, message) VALUES (%s, %s, %s)"
    values = (name, email, message)

    cursor.execute(sql, values)
    db.commit()

    return redirect("/")

# ================= REGISTER =================
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        sql = "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, password)

        cursor.execute(sql, values)
        db.commit()

        return redirect("/login")

    return render_template("register.html")

# ================= LOGIN =================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        sql = "SELECT * FROM users WHERE email=%s AND password=%s"
        values = (email, password)

        cursor.execute(sql, values)
        user = cursor.fetchone()

        if user:
            # store user in session
            session["user"] = user["username"]
            session["email"] = user["email"]
            return redirect("/")
        else:
            return "Invalid Email or Password"

    return render_template("login.html")

# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
