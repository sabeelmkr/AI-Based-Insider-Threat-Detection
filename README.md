# 🛡️ AI-Based Insider Threat Detection System

An AI-powered cybersecurity platform for detecting insider threats using user behavioral analytics, machine learning, and the CERT Insider Threat Dataset.

The system analyzes employee activities such as logon events, device usage, file access, emails, web browsing, LDAP information, and psychometric data to identify potentially malicious insiders before serious security incidents occur.

---

# Features

## Authentication
- JWT Authentication
- Role-Based Access Control (Admin / Analyst)
- Secure Login API
- Default Admin Setup

---

## User Management
- Create Users
- List Users
- User Roles
- Active User Management

---

## Telemetry Ingestion

Supports ingestion of CERT v4.2 datasets including:

- Logon
- Device
- File
- Email
- HTTP
- LDAP
- Psychometric

Features include:

- CSV Upload
- Bulk Data Processing
- Duplicate Detection
- Timestamp Validation
- Data Cleaning
- Database Storage

---

## Dashboard

- Threat Overview
- Active Users
- High Risk Users
- Threat Timeline
- User Risk Matrix
- AI Insights
- Audit Logs

---

## Machine Learning

The backend is designed to integrate an AI-based insider threat detection model.

Planned capabilities include:

- Threat Prediction
- Risk Scoring
- User Behaviour Analysis
- Feature Engineering
- Explainable AI
- Threat Classification

---

## Backend

Built using:

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL
- JWT Authentication
- Pydantic
- REST APIs

---

## Frontend

Built using:

- React
- TypeScript
- Vite
- TailwindCSS
- Responsive Dashboard
- API Integration

---

# Tech Stack

## Frontend

- React
- TypeScript
- Vite
- TailwindCSS
- Axios

## Backend

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL
- Python

## Machine Learning

- PyTorch
- NumPy
- Pandas
- Scikit-Learn

## Authentication

- JWT
- OAuth2 Password Flow

---

# Project Structure

```
AI-Based Insider Threat Detection System
│
├── backend
│   ├── app
│   │   ├── api
│   │   ├── core
│   │   ├── database
│   │   ├── models
│   │   ├── schemas
│   │   ├── services
│   │   ├── ml
│   │   └── main.py
│   │
│   ├── alembic
│   ├── requirements.txt
│   └── .env
│
├── frontend
│   ├── src
│   ├── public
│   └── package.json
│
├── dataset
│
├── docs
│
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/AI-Based-Insider-Threat-Detection.git
cd AI-Based-Insider-Threat-Detection
```

---

## Backend Setup

Create Virtual Environment

```bash
python -m venv .venv
```

Activate

### Windows

```bash
.venv\Scripts\activate
```

Install Requirements

```bash
pip install -r backend/requirements.txt
```

Run Backend

```bash
python -m uvicorn backend.app.main:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# API Documentation

Interactive API documentation is available at:

```
http://127.0.0.1:8000/docs
```

OpenAPI JSON

```
http://127.0.0.1:8000/openapi.json
```

---

# Dataset

This project is designed to work with the

**CERT Insider Threat Dataset v4.2**

The system processes multiple event types including:

- Logon
- Device
- File
- Email
- HTTP
- LDAP
- Psychometric

---

# Security Features

- JWT Authentication
- Password Hashing
- Role-Based Authorization
- Protected API Endpoints
- Audit Logging

---

# Future Improvements

- Real-time Threat Detection
- Live Dashboard Updates
- Explainable AI (XAI)
- Model Retraining Pipeline
- SHAP Feature Importance
- Email Alerts
- SIEM Integration
- Docker Deployment
- Kubernetes Deployment
- Redis Task Queue
- CI/CD Pipeline

---

# Screenshots

> Add dashboard screenshots here.

---

# Authors

**Mohammad Sabeel Makandar**

B.E. Computer Science Engineering

Secab Institute of Engineering and Technology

---

# License

This project is developed for academic purposes as a major project.

---

# Acknowledgements

- CERT Insider Threat Dataset
- FastAPI
- React
- PostgreSQL
- SQLAlchemy
- PyTorch
- Vite
- TailwindCSS
