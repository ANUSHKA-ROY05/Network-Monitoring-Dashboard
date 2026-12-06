# Network Monitor Dashboard

## Student Details
- Name: Anushka Roy
- Roll Number: 23105129025
- Branch: Computer Science & Engineering
- College: Katihar engineering college , katihar
- Email: roy916968@gmail.com

## Project Description
A Python-based network monitoring application that checks device availability and TCP port status, and displays the results through a Flask web dashboard.





## Features

- Device availability monitoring using ping.
- TCP port monitoring using Python sockets.
- Automatic monitoring at regular intervals.
- Real-time status display through a Flask dashboard.
- UP and DOWN device status indicators.
- OPEN and CLOSED port status indicators.
- CSV-based monitoring history.
- Dashboard statistics for total, online and offline devices.
- Recent monitoring history displaying the latest 10 records.
- Error handling for network and port-checking operations.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- TCP Sockets
- CSV
- Git and GitHub

## Project Structure

```text
Network-Monitor-Dashboard/
├── app.py
├── monitor.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── logs/
│   └── monitoring.csv
├── screenshots/
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Network-Monitor-Dashboard
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

1. Start the local HTTP test server in a separate terminal:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

2. Start the Flask dashboard:

```bash
python app.py
```

3. Open the dashboard in your browser:

```text
http://127.0.0.1:5000
```

## Screenshots

Project screenshots are available in the `screenshots/` directory.

## Safety Note

This project is intended for localhost and authorized lab environments only. Monitor only devices and ports you have permission to test.

## Learning Outcomes

- Understanding IP addresses and TCP ports.
- Using Python sockets for port checking.
- Using subprocess for ping operations.
- Building a web application with Flask.
- Working with CSV files for monitoring logs.
- Integrating a Python backend with an HTML/CSS frontend.
- Using Git and GitHub for version control.
