# 🌡️ Cloud-Based Temperature Monitoring System

A Python-based IoT simulation project that generates temperature readings, stores them in a Supabase cloud database, and visualizes the data through a Flask web dashboard.

---

## 📌 Project Overview

This project simulates an IoT temperature sensor by generating random temperature values between **20°C and 40°C** every 5 seconds.

The generated data is uploaded to a **Supabase Cloud Database** and displayed on a **Flask Web Dashboard** featuring:

- Real-time temperature records
- Interactive temperature chart
- Statistical summary cards
- Automatic dashboard refresh

---

## 🚀 Features

### Sensor Simulation
- Generates random temperatures between 20°C and 40°C
- Creates a new reading every 5 seconds
- Records:
  - Temperature
  - Date
  - Time
  - Timestamp

### Cloud Storage
- Stores readings in Supabase PostgreSQL Database
- Uploads data automatically
- Displays upload confirmation in terminal

### Web Dashboard
- Displays all temperature records in a table
- Visualizes temperature trends using Chart.js
- Auto-refreshes every 5 seconds
- Shows:
  - Latest Temperature
  - Average Temperature
  - Highest Temperature
  - Lowest Temperature

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Programming |
| Flask | Web Framework |
| Supabase | Cloud Database |
| Chart.js | Data Visualization |
| HTML/CSS | Frontend Design |

---

## 📂 Project Structure

```text
TemperatureMonitoring/
│
├── templates/
│   └── index.html
│
├── app.py
├── sensor.py
├── test_supabase.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🗄️ Database Schema

Table Name: `temperature_readings`

| Column | Data Type |
|----------|----------|
| id | Integer (Primary Key) |
| temperature | Float |
| date | Date |
| time | Time |
| timestamp | Timestamp |

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git

cd YOUR_REPOSITORY
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Step 1: Start Sensor Simulation

```bash
python sensor.py
```

Example Output:

```text
Temperature: 26.8°C | Time: 10:15:05 | Uploaded Successfully
Temperature: 27.4°C | Time: 10:15:10 | Uploaded Successfully
Temperature: 28.1°C | Time: 10:15:15 | Uploaded Successfully
```

---

### Step 2: Start Flask Dashboard

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 📊 Dashboard Features

### Temperature Statistics

- Latest Temperature
- Average Temperature
- Highest Temperature
- Lowest Temperature

### Visualization

- Interactive Line Chart
- Temperature vs Time
- Automatic Refresh Every 5 Seconds

### Records Table

Displays all stored temperature readings retrieved from Supabase.

---

## 🔄 System Workflow

```text
Sensor Simulation
       │
       ▼
Generate Temperature
       │
       ▼
Upload to Supabase
       │
       ▼
Flask Retrieves Data
       │
       ▼
Dashboard Updates
       │
       ▼
Table + Chart Display
```

---

## 📷 Screenshots

### Supabase Database
(Add screenshot here)

### Dashboard
(Add screenshot here)

---

## 🎯 Future Improvements

- User Authentication
- Date Range Filtering
- CSV Export
- Real IoT Sensor Integration
- Advanced Analytics
- Mobile Responsive Dashboard

---

## 👨‍💻 Author

**Jayasree A B**

Cloud-Based Temperature Monitoring System using Python, Flask, Supabase, and Chart.js.
