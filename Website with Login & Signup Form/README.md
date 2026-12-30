
# 🔐 Website with Login & Signup Form

A web-based authentication project built using **Python, Flask, MySQL, HTML, CSS, and JavaScript**. This project focuses on implementing user registration and login functionality with a responsive and interactive user interface.

The project is currently under development, with features and improvements being added progressively.

## 🚀 Features

- User Registration (Sign Up)
- User Authentication (Login)
- MySQL Database Integration
- Responsive User Interface
- Interactive Login and Signup Forms
- Logout Functionality
- Error Handling
- Session and Authentication Improvements
- Continuous Development and Enhancements

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework |
| MySQL | Database management |
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |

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
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   └── error.html
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ayush-anand-sharma/Python-Mini-Projects.git
```

### 2. Navigate to the Project Directory

```bash
cd "Python-Mini-Projects/Website with Login & Signup Form"
```

### 3. Create a Virtual Environment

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

### 4. Install Dependencies

```bash
pip install flask mysql-connector-python
```

### 5. Configure the Database

Make sure MySQL Server is installed and running.

Create the database and required table:

```sql
CREATE DATABASE python_167;

USE python_167;

CREATE TABLE data (
    email VARCHAR(255) PRIMARY KEY,
    password VARCHAR(255) NOT NULL
);
```

Configure your MySQL connection credentials in the application before running it.

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 📌 Application Overview

The application provides a web interface where users can interact with registration and authentication functionality.

The backend handles incoming requests, communicates with the MySQL database, and manages the application's authentication flow.

The frontend provides interactive forms and a responsive interface for user interaction.

## 🔧 Development

This project is continuously evolving. New features, improvements, optimizations, and fixes may be introduced as development progresses.

The codebase is structured to support further enhancements and additional functionality.

## 🔒 Security

Security and reliability are important aspects of web application development.

The project may incorporate improvements such as:

- Secure password hashing
- Parameterized database queries
- Environment-based configuration
- Secure session management
- Input validation
- CSRF protection
- Improved error handling

## 🤝 Contributing

Suggestions, feedback, and contributions are welcome!

If you would like to contribute:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a pull request.

## ⭐ Support

If you find this project interesting or useful, consider giving the repository a ⭐ on GitHub!

---

**Made with ❤️ using Python and Flask.**
