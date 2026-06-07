# AI Helpdesk Ticket Classifier

An AI-powered helpdesk ticket classification system built with Python, Machine Learning and Streamlit.

This project automatically analyzes IT support tickets and predicts the most likely category, priority level and responsible support team. It also provides confidence scores, suggested responses and operational analytics dashboards.

---

## Project Overview

IT support teams often spend significant time manually reviewing, categorizing and routing incoming support requests.

This project demonstrates how Machine Learning can automate the ticket triage process by:

* Classifying support tickets into predefined categories
* Predicting ticket priority levels
* Routing tickets to the appropriate support team
* Providing confidence scores for predictions
* Supporting bulk ticket analysis through CSV uploads
* Delivering operational analytics through an interactive dashboard

This project was developed as a portfolio project to demonstrate practical skills in:

* Machine Learning
* IT Support Operations
* Business Process Automation
* Data Analytics
* Dashboard Development
* Python Application Development

---

## Features

### Single Ticket Analysis

Analyze individual helpdesk tickets and receive:

* Predicted Category
* Predicted Priority
* Suggested Support Team
* Confidence Scores
* Explanation of Prediction
* Suggested First Response

### Bulk CSV Analysis

Upload a CSV file containing multiple tickets and automatically classify all records.

### Operational Analytics Dashboard

Provides:

* Total Tickets Processed
* Critical Ticket Count
* High Priority Ticket Count
* Most Frequent Category
* Department Workload Analysis
* Category Distribution Summary
* Priority Distribution Summary

### Machine Learning Models

#### Ticket Categories

* Hardware
* Software
* Network
* Security
* Access / Accounts
* Email / Microsoft 365
* Printer
* Other

#### Priority Levels

* Low
* Medium
* High
* Critical

---

## Project Architecture

```text
Synthetic Helpdesk Dataset
            │
            ▼
Data Preprocessing
            │
            ▼
TF-IDF Vectorization
            │
            ▼
Machine Learning Models
      ┌─────────────┐
      │ Category ML │
      └─────────────┘
      ┌─────────────┐
      │ Priority ML │
      └─────────────┘
            │
            ▼
Business Rules Engine
            │
            ▼
Streamlit Application
            │
            ▼
Analytics Dashboard
```

---

## Technology Stack

| Component         | Technology    |
| ----------------- | ------------- |
| Language          | Python        |
| Data Processing   | pandas, NumPy |
| Machine Learning  | scikit-learn  |
| Visualization     | Altair        |
| Web Interface     | Streamlit     |
| Model Persistence | Joblib        |
| Testing           | Pytest        |

---

## Project Structure

```text
ai-helpdesk-ticket-classifier/

├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── ticket_category_classifier.joblib
│   └── ticket_priority_classifier.joblib
│
├── notebooks/
│
├── reports/
│
├── screenshots/
│
├── src/
│
├── tests/
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ai-helpdesk-ticket-classifier.git

cd ai-helpdesk-ticket-classifier
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app/streamlit_app.py
```

---

## Example Ticket

### Input

```text
My VPN disconnects every few minutes while working remotely.
```

### Output

```text
Category: Network

Priority: High

Department: Network Team

Confidence Score: 82%
```

---

## Screenshots

### Home Page

![Home Page](screenshots/home_page.png)

### Single Ticket Analysis

![Single Ticket Analysis](screenshots/single_prediction.png)

### Bulk Ticket Analysis

![Bulk Analysis](screenshots/bulk_analysis.png)

### Analytics Dashboard

![Dashboard](screenshots/dashboard.png)

---

## Testing

Run all tests:

```bash
pytest
```

Current project status:

```text
8 Tests Passed
```

---

## Current Limitations

* Uses synthetic helpdesk ticket data
* Designed as a portfolio prototype
* Not connected to production ticketing systems
* Not intended for enterprise deployment
* No real-time integrations

---

## Future Improvements

### Version 2 – LLM Enhanced

* Local LLM integration using Ollama
* Ticket summaries
* Root cause analysis
* Troubleshooting recommendations
* AI-generated support responses

### Version 3 – Enterprise Features

* REST API
* Docker Deployment
* User Authentication
* Microsoft Teams Integration
* Microsoft 365 Email Ingestion
* Jira Integration
* Zendesk Integration
* SLA Prediction Dashboard

---

## Skills Demonstrated

* Machine Learning Classification
* Natural Language Processing
* Feature Engineering
* Data Analysis
* Business Rules Design
* Dashboard Development
* Software Testing
* Python Development
* Streamlit Application Development
* IT Service Management Concepts

---

## Author

**Yannis Vichas**

BSc IT for Business

Artificial Intelligence & Business Technology Enthusiast

Portfolio Project – 2026

---

MIT License
