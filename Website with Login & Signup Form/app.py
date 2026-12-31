from flask import Flask, render_template, request, make_response, session
import mysql.connector as sql

app = Flask(__name__)
app.secret_key = "Ayush2004"

@app.route("/")
def home():
    # if request.cookies.get("email"):
    if session.get("email"):
        return render_template("login.html")
    return render_template("index.html")

@app.route("/aftersignup", methods=["post", "get"])
def signup():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
    
    try:
        conn = sql.connect(user="root", password="Ayush@2004", database="python_167")
        cur = conn.cursor()
        query = f"insert into data values ('{email}','{password}')"
        cur.execute(query)
    
    except Exception as error:
        return render_template("error.html", error = error)
        
    else:
        conn.commit()
        return render_template("signup.html")
    
@app.route('/afterlogin', methods=["post", "get"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
    
    try:
        conn = sql.connect(user="root", password="Ayush@2004", database="python_167")
        cur = conn.cursor()
        query = f"select * from data where email = '{email}' and password = '{password}'"
        cur.execute(query)
        data = cur.fetchall()
        
    except Exception as error:
        return render_template("error.html", error = error)
            
    else:
        if data:
            # resp = make_response(render_template('login.html'))
            # resp.set_cookie("email",email)
            # return resp
            
            session["email"] = email
            return render_template("login.html")
        else:
            msg = "Invalid Credentials"
            return render_template("error.html", error = msg)
        

@app.route('/logout')
def logout():
    # resp = make_response(render_template('index.html'))
    # resp.delete_cookie("email")
    # return resp
    session.clear()
    return render_template("index.html")

app.run(debug=True)