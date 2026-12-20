# WebShield 🛡️🌐
### Passive Website Security Assessment & Reporting Tool

**WebShield** is a safe, passive website security scanner built with **Python, FastAPI, Streamlit, SQLite, and ReportLab**.

It checks authorized websites for HTTPS enforcement, TLS certificate and protocol issues, missing HTTP security headers, insecure cookies, and server header information disclosure.

The application calculates a security score between 0 and 100, stores scan history in SQLite, provides remediation recommendations, and generates downloadable PDF security assessment reports.

---

## Features

- 🔐 **Authorization Gate** – Requires users to confirm website ownership or permission before launching an assessment.
- 🌐 **HTTPS Enforcement Checks** – Identifies websites that do not enforce HTTPS.
- 🔒 **TLS Certificate Inspection** – Checks for expired or untrusted certificates and hostname mismatches.
- 🛡️ **TLS Protocol Assessment** – Identifies deprecated TLS 1.0 and TLS 1.1 protocol support.
- 📋 **HTTP Security Header Inspection** – Checks HSTS, Content-Security-Policy (CSP), X-Frame-Options, X-Content-Type-Options and Referrer-Policy.
- 🍪 **Cookie Security Inspection** – Checks whether cookies include appropriate Secure flags.
- 🔍 **Server Header Disclosure** – Identifies server information exposed through HTTP response headers.
- 📊 **Security Score (0–100)** – Calculates an overall security score based on identified findings.
- 💡 **Remediation Recommendations** – Provides suggestions for fixing identified security weaknesses.
- 🗄️ **Scan History** – Stores previous assessment results in SQLite.
- 📄 **PDF Reports** – Generates downloadable security assessment reports using ReportLab.

---

## The Problem

Website security is important, but understanding basic security configurations can be difficult for beginners and developers.

Some common questions include:

- Is the website enforcing HTTPS?
- Is its TLS certificate valid?
- Does it support outdated TLS protocols?
- Are important HTTP security headers missing?
- Are cookies configured securely?
- Is unnecessary server information exposed?
- How serious are the identified security weaknesses?
- How can these weaknesses be fixed?

Manually inspecting these configurations can be time-consuming, especially for students and developers who are learning website security.

## The Solution

We created **WebShield**.

WebShield provides a centralized interface for passive website security assessment.

Instead of manually inspecting every HTTP response and TLS configuration, users can enter an authorized website URL and receive an organized security assessment.

The system checks security configurations, identifies potential weaknesses, calculates a security score, stores assessment history and generates PDF reports.

---

## Technical Details

### Technologies/Components Used

**For Software:**

**Programming Language:**
- Python

**Backend:**
- FastAPI
- Uvicorn
- Pydantic

**Frontend:**
- Streamlit

**Database:**
- SQLite

**Networking & Security Inspection:**
- Requests
- SSL
- Socket
- urllib.parse

**Reporting:**
- ReportLab

**Development Tools:**
- Visual Studio Code
- Kali Linux
- Windows 11
- WSL 2
- Git
- GitHub

**For Hardware:**

No dedicated hardware required.

This is a completely software-based website security assessment application. 🛡️💻

---

## Implementation

The project uses a Python-based modular architecture with FastAPI as the backend and Streamlit as the frontend.

### 1. Website Security Scanner

**File:** `scanner.py`

The scanner performs passive security configuration checks.

Features:

- HTTPS enforcement inspection.
- TLS certificate validation.
- Certificate expiry checks.
- Certificate hostname verification.
- TLS protocol compatibility assessment.
- HTTP security header inspection.
- Cookie security flag inspection.
- Server header information disclosure checks.

### 2. Security Scoring Engine

The application calculates a security score between 0 and 100.

The scoring system starts at 100 and deducts points based on identified findings.

| Severity | Deduction |
|---|---:|
| High | -20 |
| Medium | -10 |
| Low | -5 |
| Info | 0 |

The final score is limited to the range of 0–100.

The score provides a simplified overview of the website's assessed security configuration and is not a guarantee that the website is secure.

### 3. FastAPI Backend

**File:** `api.py`

The backend manages scanner operations and API requests.

Features:

- Scan request handling.
- Authorized URL assessment.
- Security finding collection.
- Database integration.
- Scan history retrieval.
- Individual scan details.
- PDF report generation.

### 4. Streamlit Dashboard

**File:** `app.py`

The frontend provides an interactive interface for website security assessment.

Features:

- Website URL input.
- Authorization confirmation.
- Scan initiation.
- Security score display.
- Vulnerability and finding summaries.
- Severity classification.
- Remediation recommendations.
- Scan history.
- PDF report download.

### 5. Database Management

**File:** `database.py`

SQLite stores previous assessment results.

Features:

- Scan record storage.
- Assessment history.
- Finding details.
- Scan identification.
- Historical result retrieval.

Database file:

`webshield.db`

### 6. PDF Report Generation

**File:** `report_gen.py`

The application uses ReportLab to generate structured PDF security reports.

Reports include:

- Target website.
- Assessment information.
- Overall security score.
- Identified security findings.
- Severity classification.
- Remediation recommendations.

---

## Project Structure

```text
webshield/
│
├── api.py             # FastAPI backend and REST endpoints
│
├── app.py             # Streamlit frontend dashboard
│
├── database.py        # SQLite database setup and queries
│
├── scanner.py         # Passive TLS, HTTP header and cookie checks
│
├── report_gen.py      # PDF report generator using ReportLab
│
├── requirements.txt   # Python dependencies
│
├── .gitignore         # Excludes virtual environments and generated files
│
└── README.md          # Project documentation
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/AthulKrishna56/webshield.git

cd webshield
```

### 2. Create and Activate a Virtual Environment

**Kali Linux / macOS:**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

**WSL 2 Tip:**

If working from `/mnt/d/`, creating the virtual environment inside your Linux home directory can be faster.

Example:

```bash
mkdir -p ~/.venvs

python3 -m venv ~/.venvs/webshield

source ~/.venvs/webshield/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

---

## Running WebShield

Open two terminals inside the WebShield project directory.

Activate the virtual environment in both terminals.

### Terminal 1 – FastAPI Backend

```bash
uvicorn api:app --reload
```

Backend address:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### Terminal 2 – Streamlit Frontend

```bash
streamlit run app.py
```

Dashboard address:

`http://localhost:8501`

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/scan` | Runs a passive security assessment on an authorized URL and stores the result. |
| GET | `/history` | Lists saved scan records. |
| GET | `/scan/{scan_id}` | Returns full details and findings for a specific scan. |
| GET | `/report/{scan_id}` | Generates and downloads the PDF report for a scan. |

---

## Project Documentation

### System Architecture

```text
                  🛡️ WEBSHIELD
                        |
                        ▼
               ┌─────────────────┐
               │    Streamlit    │
               │    Frontend     │
               │     app.py      │
               └────────┬────────┘
                        |
                   HTTP Requests
                        |
                        ▼
               ┌─────────────────┐
               │     FastAPI     │
               │     Backend     │
               │      api.py     │
               └────────┬────────┘
                        |
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
   ┌────────────┐ ┌────────────┐ ┌────────────┐
   │  Scanner   │ │  Database  │ │   Report   │
   │            │ │            │ │ Generator  │
   │ scanner.py │ │database.py │ │report_gen.py│
   └─────┬──────┘ └────────────┘ └────────────┘
         |
         ▼
   ┌─────────────────────┐
   │ Authorized Website  │
   │                     │
   │ HTTPS / TLS         │
   │ HTTP Headers        │
   │ Cookie Configuration│
   └─────────────────────┘
```

### Assessment Workflow

```text
START
  |
  ▼
Launch WebShield
  |
  ▼
Open Streamlit Dashboard
  |
  ▼
Enter Website URL
  |
  ▼
Confirm Authorization
  |
  ▼
Start Passive Security Assessment
  |
  ▼
Inspect HTTPS Configuration
  |
  ▼
Validate TLS Certificate
  |
  ▼
Inspect TLS Protocol Support
  |
  ▼
Check HTTP Security Headers
  |
  ▼
Inspect Cookie Security Flags
  |
  ▼
Check Server Header Disclosure
  |
  ▼
Identify Security Findings
  |
  ▼
Classify Severity
  |
  ▼
Calculate Security Score
  |
  ▼
Generate Remediation Recommendations
  |
  ▼
Store Results in SQLite
  |
  ▼
Display Dashboard Results
  |
  ▼
Generate PDF Report
  |
  ▼
END
```

---

## Security Scoring Example

The following is an illustrative scoring example.

```text
           Initial Score: 100
                   |
                   ▼
          Identify Findings
                   |
          ┌────────┼────────┐
          ▼        ▼        ▼
        High    Medium     Low
         -20      -10       -5
          |        |        |
          └────────┼────────┘
                   |
                   ▼
          Calculate Final Score
                   |
                   ▼
             Final Score
                  65
```

**Example:**

| Finding | Severity | Deduction |
|---|---|---:|
| Missing important security header | High | -20 |
| Insecure cookie configuration | Medium | -10 |
| Server information disclosure | Low | -5 |
| **Final Score** | | **65/100** |

The score is illustrative; actual deductions depend on the findings returned by the scanner.

---

## Safe Test Targets

The following publicly available test websites are designed to demonstrate different TLS and HTTPS configurations.

| Test Website | Purpose |
|---|---|
| https://expired.badssl.com | Expired TLS certificate |
| https://self-signed.badssl.com | Self-signed certificate |
| https://wrong.host.badssl.com | Hostname mismatch |
| https://tls-v1-0.badssl.com:1010 | Deprecated TLS 1.0 |
| https://hsts.badssl.com | HSTS configuration |
| http://http.badssl.com | HTTP without HTTPS |
| http://127.0.0.1:8000 | Local backend test |

Use these public test endpoints only for their intended demonstration purposes, subject to their service terms. The local backend can be used to verify local connectivity, but is not necessarily a representative website security test target.

---

## Screenshots

### 1. WebShield Dashboard

![WebShield Dashboard](screenshots/dashboard.png)

Main dashboard displaying the website assessment interface and security score.

### 2. Security Assessment Results

![Security Results](screenshots/results.png)

Displays identified TLS, HTTPS, header and cookie configuration findings.

### 3. Scan History

![Scan History](screenshots/history.png)

Shows previously saved website security assessments.

### 4. PDF Security Report

![PDF Report](screenshots/pdf-report.png)

Example of the downloadable website security assessment report.

*Replace the screenshot paths with actual images from the repository.*

---

## Project Demo

### Video

[Add your demo video link here]

The demonstration covers:

- Starting the FastAPI backend.
- Launching the Streamlit dashboard.
- Entering an authorized website URL.
- Confirming assessment authorization.
- Running passive security checks.
- Reviewing TLS and HTTP security findings.
- Understanding the security score.
- Viewing scan history.
- Downloading the PDF report.

### Additional Demos

- [GitHub Repository](https://github.com/AthulKrishna56/webshield)
- Add application screenshots.
- Add a gameplay-style demonstration GIF.
- Add project presentation slides.
- Add PDF report examples.

---

## Author

**Athul Krishna Biju**

Sree Narayana Gurukulam College of Engineering

Kadayiruppu, Ernakulam, Kerala, India.

**GitHub:** [@AthulKrishna56](https://github.com/AthulKrishna56)

---

## ⚠️ Disclaimer

WebShield is intended strictly for educational purposes and authorized defensive website security assessments.

Only assess websites, servers and applications that you own or have explicit permission to test.

WebShield performs passive security configuration inspection and is not a comprehensive penetration testing or vulnerability exploitation tool.

Security scores and findings are indicative and should not be treated as a guarantee of overall website security.

Users are responsible for ensuring that all assessments comply with applicable laws and website service terms.

---

## Future Improvements

🤖 AI-powered explanations of website security findings.

📊 Interactive security score analytics and historical charts.

📧 Automated security assessment notifications.

🔍 Expanded TLS and certificate analysis.

🛡️ Additional HTTP security configuration checks.

📄 Customizable PDF security reports.

🗄️ Advanced scan history filtering and comparison.

🔐 Multi-user authentication and role-based access control.

🐳 Docker-based deployment.

🌐 Integration with the main CyberGuard-AI SOC dashboard.

---

## 🛡️ Final Thought

**Inspect the configuration.**

**Identify the weakness.**

**Understand the risk.**

**Strengthen website security.**

Made with ❤️ for defensive cybersecurity learning.
