# Disaster Relief Management System

A full-stack web application designed for localized disaster management, tracking affected individuals, managing relief supply inventories, coordinating volunteer availability, and logging aid distributions in real-time.

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![Database](https://img.shields.io/badge/Database-MySQL%20%7C%20SQLite-orange)

---

## 🌟 Key Features

- **Dashboard Overview**: Key metrics displaying total affected individuals, available relief supplies, registered volunteers, and distributed aid.
- **Affected Individuals Tracking**: Log names, locations, specific emergency needs (food, shelter, medical), and resolution statuses (`Pending`, `In Progress`, `Assisted`).
- **Resource Inventory Management**: Real-time management of warehouse stock levels (food, water, shelter, medical supplies) and status (`Available`, `Reserved`, `Depleted`).
- **Volunteer Coordination**: Register volunteers, contact information, operational zones, and current availability (`Available`, `Busy`, `Unavailable`).
- **Aid Distribution Logging**: Detailed records of dispatched resources, quantities, recipient details, and dates.
- **Summary Reports**: Analytical overview and recent distribution timeline.

---

## 🛠️ Technology Stack

- **Backend**: Python, Flask, Flask-CORS
- **Database Layer**: Dual support for MySQL (`mysql-connector-python`) and SQLite (zero-config local fallback)
- **Frontend**: Responsive UI built with HTML5, Tailwind CSS, and Font Awesome
- **Environment Management**: `python-dotenv`

---

## 📁 Repository Structure

```
.
├── app.py              # Flask application routes and API endpoints
├── db.py               # Database layer (MySQL & SQLite fallback)
├── db.sql              # MySQL database schema creation & sample seed data
├── templates/
│   └── index.html      # Responsive Single Page Application UI
├── .env.example        # Environment variable configuration template
├── .gitignore          # Git exclusion rules
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.9 or higher
- `pip` (Python package installer)
- *(Optional)* MySQL Server (if using MySQL database mode)

### 1. Clone the Repository

```bash
git clone https://github.com/Darshanwali0522/Disaster-Management-System-.git
cd Disaster-Management-System-
```

### 2. Set Up Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

By default, `DB_TYPE=sqlite` is enabled for instant out-of-the-box local execution without needing a running database server.

#### For MySQL Setup (Optional):
1. Import `db.sql` into your MySQL server:
   ```bash
   mysql -u root -p < db.sql
   ```
2. Update `.env`:
   ```env
   DB_TYPE=mysql
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=disaster_relief
   ```

### 5. Run the Application

```bash
python app.py
```

Access the application in your browser at: **`http://localhost:5000`**

---

## 📡 API Reference

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `GET /` | `GET` | Render web application interface |
| `/api/dashboard` | `GET` | Get summary counts for dashboard stats |
| `/api/affected` | `GET`, `POST` | Retrieve list or record affected individuals |
| `/api/resources` | `GET`, `POST` | Retrieve inventory or add new resources |
| `/api/volunteers` | `GET`, `POST` | Retrieve volunteers or register new volunteer |
| `/api/aid` | `GET`, `POST` | Retrieve aid distribution history or log new distribution |
| `/api/reports` | `GET` | Retrieve summary data and recent distributions |

---

## 🛡️ License

This project is licensed under the MIT License - see the `LICENSE` file for details.
