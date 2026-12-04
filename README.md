# 🎓 Wanna Bunk? — Your Attendance Sidekick

A simple attendance tracking application that helps students understand their attendance and calculate how many classes they can skip while maintaining a desired attendance percentage.

But this project is more than just an attendance calculator. It was built as a hands-on learning exercise to understand **how websites communicate with servers, how backend systems work, and how to inspect and reproduce HTTP communication using browser developer tools.**

## 🎯 Project Motivation

I built this project primarily to explore the interaction between frontend and backend systems.

I wanted to understand:

- How does a website communicate with its backend?
- What happens when we click a login button?
- How are usernames and passwords transmitted?
- How do cookies and sessions maintain authentication?
- How can we inspect the API requests made by a website?
- How can we reproduce those requests using Python?
- How does a backend process requests and return data to a frontend?

To explore these questions, I used my college's ETLab portal as a practical learning example and built an application around its attendance information.

## ✨ Features

- **ETLab Login:** Authenticate using student credentials.
- **Attendance Dashboard:** View subject-wise attendance information.
- **Attendance Percentage:** Display attendance percentages for individual subjects.
- **Wanna Bunk Calculator:** Calculate how many additional classes can be skipped while maintaining a chosen attendance threshold.
- **Custom Attendance Target:** Set a desired attendance percentage, with 75% as the default.
- **Dynamic Results:** Retrieve calculated bunk information from the backend.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic and ETLab communication |
| Flask | Building REST-style HTTP endpoints |
| Requests | Sending HTTP requests to ETLab |
| Pandas | Extracting attendance tables from HTML |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Sending API requests and updating the UI |
| Chrome DevTools | Inspecting website communication and network requests |

## 🔍 Learning Journey: Reverse Engineering Website Communication

One of the most important parts of this project was understanding how the ETLab website communicates with its server.

Instead of immediately searching for an API or using browser automation, I explored the requests made by the website itself.

### 1. Exploring requests using Chrome DevTools

I used Chrome DevTools, particularly the **Network tab**, to inspect the HTTP requests generated while interacting with ETLab.

I explored:

- Request URLs and HTTP methods.
- Request headers and payloads.
- Server response headers and response bodies.
- Fetch/XHR requests.
- Login form submissions and redirects.

This helped me understand that clicking a button on a website often triggers an HTTP request to a backend endpoint, which processes the request and sends a response.

### 2. Understanding authentication

While inspecting the login process, I explored how authentication works through HTTP.

Concepts I learned:

- POST requests for submitting login credentials.
- Form data and hidden form fields.
- Cookies and session management.
- CSRF tokens.
- HTTP redirects after successful authentication.
- How an authenticated session is maintained across subsequent requests.

I also learned that credentials are generally submitted during login, while subsequent requests use the established session rather than repeatedly sending the password.

### 3. Reproducing browser requests using Python

After understanding the browser's communication, I recreated the required HTTP requests using Python's `requests` library.

I used `requests.Session()` to maintain cookies across requests, allowing Python to maintain an authenticated interaction with ETLab.

I also explored how to retrieve HTML responses and extract structured attendance information from HTML tables using Pandas.

This was an important step in understanding how browser communication can be reproduced programmatically.

## ⚙️ Application Architecture

The application follows a simple frontend-backend architecture.

```text
             Student
                |
                v
        HTML / CSS / JavaScript
                |
                | HTTP Requests
                v
          Flask Backend
                |
        +-------+-------+
        |               |
        v               v
    ETLab Login    Attendance Logic
        |               |
        v               v
   Authenticated     Extract and
      Session        Process Data
        |               |
        +-------+-------+
                |
                v
           JSON Response
                |
                v
          Frontend UI
```

### Backend endpoints

| Endpoint | Method | Responsibility |
|---|---|---|
| `/login` | POST | Accept credentials and authenticate the student |
| `/attendance` | GET | Retrieve attendance information |
| `/wanna-bunk` | GET | Calculate bunkable classes using a target attendance percentage |

The Wanna Bunk endpoint accepts a query parameter:

```http
GET /wanna-bunk?target_percentage=85
```

The backend performs the calculation and returns the result as JSON.

## 🎨 Frontend

The frontend uses a playful **Candy Pop** colour scheme.

- Background: `#FFFFFF`
- Primary: `#FF3D81`
- Secondary: `#6C63FF`
- Accent: `#FFD93D`
- Text: `#1B1B2F`

The goal was to keep the interface simple, readable and interactive.

## 📚 Key Concepts Explored

This project helped me gain practical exposure to:

- HTTP request-response cycle.
- GET and POST methods.
- Request headers, payloads and response bodies.
- Cookies and session management.
- CSRF protection.
- HTTP redirects.
- Browser Network inspection using Chrome DevTools.
- Reproducing HTTP requests using Python.
- HTML parsing and data extraction with Pandas.
- REST-style backend endpoint design.
- JSON data exchange between frontend and backend.
- Cross-Origin Resource Sharing (CORS).
- Connecting a JavaScript frontend to a Flask backend.

## 🚀 Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/Keshav-Nishath/wanna-bunk-Your-attendance-sidekick.git

cd wanna-bunk-Your-attendance-sidekick
```

### 2. Install dependencies

```bash
pip install flask flask-cors requests pandas lxml
```

### 3. Start the Flask backend

```bash
python app.py
```

The backend runs locally at:

```text
http://127.0.0.1:5000
```

### 4. Launch the frontend

Open `wanna_bunk_frontend.html` using VS Code Live Server.

The frontend will typically run at:

```text
http://127.0.0.1:5500
```

Make sure the frontend API configuration points to your Flask backend.

## ⚠️ Important Notes

- This project was developed for educational purposes and personal use.
- It interacts with ETLab using the authenticated student's own account.
- It is not an official ETLab application or integration.
- The application depends on ETLab's current website structure and request behaviour. Changes to the portal may break the integration.
- Never commit passwords, cookies, session IDs, CSRF tokens or other authentication secrets to GitHub.
- Use your own authorized account and respect the portal's terms and access restrictions.

## 💡 What I Learned

The biggest takeaway from this project was understanding that a website is not just its frontend.

Behind every login form, button and dashboard, there is communication happening between a client and a server.

By inspecting those interactions, reproducing requests in Python, processing the responses and building my own Flask backend, I got a much clearer understanding of how web applications work internally.

This project was a practical way to move beyond simply using websites and start understanding how they work behind the scenes.

---

**Built as a hands-on learning project by [Keshav Nishath](https://github.com/Keshav-Nishath).**
