
# 🔐 Website with Login & Signup Form

A simple and responsive **Login & Signup Website** built using Python Flask, MySQL, HTML, CSS, and JavaScript. This project demonstrates basic user authentication, account registration, database connectivity, and session handling through cookies.

## ✨ Features

- 🔑 User Login Authentication
- 📝 New User Registration (Signup)
- 🗄️ MySQL Database Integration
- 🍪 Cookie-based Login Tracking
- 🚪 Logout Functionality
- ⚡ Interactive Login & Signup Popup
- 📱 Responsive Web Design
- ❌ Error Handling for Invalid Credentials

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Flask | Web Framework |
| MySQL | Database Management |
| HTML5 | Webpage Structure |
| CSS3 | Styling and Responsive Design |
| JavaScript | Frontend Interactions |
| MySQL Connector | Python-MySQL Connectivity |

## 📂 Project Structure

```text
Website with Login & Signup Form/
│
├── app.py
│
├── static/
│   ├── images/
│   ├── script.js
│   └── style.css
│
└── templates/
    ├── error.html
    ├── index.html
    ├── login.html
    └── signup.html
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ayush-anand-sharma/Python-Mini-Projects.git
```

### 2. Navigate to the Project Directory

```bash
cd Python-Mini-Projects/"Website with Login & Signup Form"
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Required Libraries

```bash
pip install flask mysql-connector-python
```

### 5. Configure MySQL Database

Open MySQL and execute the following SQL commands:

```sql
CREATE DATABASE python_167;

USE python_167;

CREATE TABLE data (
    email VARCHAR(255) PRIMARY KEY,
    password VARCHAR(255) NOT NULL
);
```

Make sure your MySQL credentials in `app.py` match your local database configuration.

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🔄 Application Workflow

1. Open the website in your browser.
2. Click the **Login** button to access the authentication popup.
3. New users can switch to the Signup form.
4. Enter your email and password to register.
5. User credentials are stored in the MySQL database.
6. Existing users can log in using their registered credentials.
7. After successful authentication, the application sets an email cookie.
8. Click Logout to remove the cookie and return to the home page.

## 🌐 Application Routes

| Route | Method | Description |
|---|---|---|
| `/` | GET | Displays the home page |
| `/aftersignup` | POST | Registers a new user |
| `/afterlogin` | POST | Authenticates user credentials |
| `/logout` | GET | Logs out the user |

## 🔒 Security Notes

This project is intended for learning and demonstration purposes.

Before using it in production, consider implementing:

- Password hashing instead of storing plain-text passwords.
- Parameterized SQL queries to prevent SQL injection.
- Environment variables for database credentials.
- Secure Flask sessions instead of relying on a plain email cookie.
- CSRF protection and HTTPS.
- Debug mode disabled in production.

## 🚀 Future Improvements

- [ ] Password hashing and secure authentication.
- [ ] Forgot Password functionality.
- [ ] Email verification.
- [ ] User dashboard.
- [ ] Profile management.
- [ ] Improved session management.
- [ ] Better form validation.

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub!

---

<p align="center">
  Made with ❤️ using Python Flask and MySQL
</p>
