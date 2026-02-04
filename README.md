# 📦 FastBox – Mystery Delivery System

FastBox is a **FastAPI-based logistics simulator** that models one full day of delivery operations for a fictional delivery company.

It simulates how **packages are assigned to delivery agents**, how much **distance each agent travels**, and identifies the **most efficient agent** based on delivery efficiency.

This project is designed to be:

* ✅ Easy to run locally
* ✅ Easy to test (file-based & API-based)
* ✅ Cleanly structured (service-oriented)
* ✅ Assignment / interview ready

---

## 🚀 Features

* Parse delivery data from **JSON input**
* Assign packages to the **nearest delivery agent**
* Calculate **Euclidean distance** for deliveries
* Generate a **daily delivery report**
* Identify the **best (most efficient) agent**
* Run via:

  * 🧪 Local test script (`test.py`)
  * 🌐 REST API (FastAPI + Swagger)

---

## 🏗️ Project Structure

```
FastBox/
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── simulate.py      # API endpoint
│   ├── core/
│   │   └── config.py            # App configuration
│   ├── data/
│   │   └── data.json            # Sample input JSON
│   ├── models/
│   │   └── schemas.py           # Pydantic schemas
│   ├── services/
│   │   └── simulator.py         # Business logic
│   ├── utils/
│   │   └── distance.py          # Euclidean distance
│   └── main.py                  # FastAPI entry point
│
├── test.py                      # Local test runner
├── report.json                  # Generated output
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 0️⃣ Environment Setup (Recommended)

It is strongly recommended to run this project inside a **Python virtual environment** to avoid dependency conflicts.

#### ▶️ Create Virtual Environment

```bash
python3 -m venv fbox
```

#### ▶️ Activate Virtual Environment

**macOS / Linux**

```bash
source fbox/bin/activate
```

**Windows (PowerShell)**

```powershell
fbox\Scripts\Activate.ps1
```

Once activated, your terminal should show `(fbox)`.

---

## ⚙️ Setup Instructions

### 1️⃣ Create & Activate Virtual Environment

```bash
python3 -m venv fbox
source fbox/bin/activate
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🧪 Running the Simulation (Local Test)

You can run the simulator **without starting the API**.

### ▶️ Run Using JSON File

```bash
python test.py --mode json
```

* Loads input from `app/data/data.json`
* Runs simulation
* Prints report & best agent

---

### ▶️ Run Using Manual Input

```bash
python test.py --mode manual
```

* Uses hardcoded sample data
* Useful for logic testing

---

## 🌐 Running via FastAPI (API Mode)

### ▶️ Start the Server

```bash
uvicorn app.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

### ▶️ Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

### ▶️ Test `/simulate` Endpoint

**POST** `/simulate`

#### Sample Request Body

```json
{
  "warehouses": {
    "W1": [0, 0],
    "W2": [50, 50],
    "W3": [100, 100]
  },
  "agents": {
    "A1": [5, 5],
    "A2": [60, 60],
    "A3": [95, 95]
  },
  "packages": [
    { "id": "P1", "warehouse": "W1", "destination": [30, 30] },
    { "id": "P2", "warehouse": "W2", "destination": [70, 70] }
  ]
}
```

---

### ✅ API Response

```json
{
  "report": {
    "A1": {
      "packages_delivered": 2,
      "total_distance": 85.32,
      "efficiency": 42.66
    }
  },
  "best_agent": "A1"
}
```

A `report.json` file will also be generated automatically.

---

## 📊 How Efficiency Is Calculated

```
Efficiency = Total Distance Traveled / Packages Delivered
```

Lower efficiency means better performance.

---

## 🧠 Design Philosophy

* **API layer** → Handles requests & responses
* **Service layer** → Core business logic
* **Utils layer** → Reusable math helpers
* **Schemas** → Input/output validation

This separation makes the system easy to test, scale, and extend.
