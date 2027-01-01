from flask import Flask, render_template, request, session
import mysql.connector
app = Flask(__name__)

app.secret_key = "dfdiegogegegerkeevkmdeogsbfdds"

@app.route("/")
def home():
    if session.get("Email"):
        return render_template("header.html")
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

@app.route("/services")
def service():
    return render_template("services.html")

@app.route("/contact", methods = ["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        number = request.form.get("number")
        message = request.form.get("message")
        
        print(name)
        print(email)
        print(number)
        print(message)
                
        try:
            conn = mysql.connector.connect(user = "root", password = "Ayush@2004", database = "contact")
            print("Database Connected")
            cur = conn.cursor()
            query = f"INSERT INTO data (name, email, number, message) values(%s, %s, %s, %s)"
            cur.execute(query,(name, email, number, message))
            
            conn.commit()
            session["email"] = email
            session["name"] = name
            return render_template("contact.html")
        except Exception as error:
            return render_template("error.html", error=error)
            
    
    return render_template("contact.html")

app.run(debug=True)