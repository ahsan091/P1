<div align="center">
  <img src="static/images/favicon.svg" alt="SecureFlow Logo" width="100"/>
  <h1>SecureFlow Solutions</h1>
  <p><strong>Professional Web Application Penetration Testing & Security Assessment Lab</strong></p>

  <p>
    <img alt="Python Version" src="https://img.shields.io/badge/Python-3.8%2B-blue?logo=python">
    <img alt="Flask Version" src="https://img.shields.io/badge/Flask-2.x-lightgrey?logo=flask">
    <img alt="Database" src="https://img.shields.io/badge/SQLite-Built--in-003B57?logo=sqlite">
    <img alt="License" src="https://img.shields.io/badge/License-MIT-green">
  </p>
</div>

<br>

## 📖 Overview
**SecureFlow Solutions** is a fictional IT consulting firm platform designed as a comprehensive, self-contained educational tool for demonstrating web application vulnerabilities and their respective secure coding remediations. 

Built on a lightweight Python/Flask stack with a zero-configuration SQLite database, it provides a realistic Client Service Portal mimicking a modern SaaS application. Practitioners can dynamically toggle between vulnerable code paths and their hardened counterparts to directly observe offensive exploitation and defensive mitigations.

## ✨ Core Features
The platform offers an authentic 7-page user interface built with premium vanilla CSS responsive design:
- **Authentication Flow:** Secure and insecure authentication, registration, and session logic.
- **Client Dashboard:** Post-login analytics, support metrics, and platform status.
- **Helpdesk Ticketing:** Full CRUD capabilities for IT support tickets with varying severity scopes.
- **Account Management:** Profile data modifications including HTML-enabled bio descriptions.
- **Admin Panel:** Global administrative oversight exposing all user statistics and ticket metadata.

## 🛡️ Security Modes
The platform's underlying security posture is completely controlled by a single environment variable: `SECURITY_MODE`.

- **Vulnerable Environment (Default)**: `export SECURITY_MODE=vulnerable`
  - Purposefully exposes endpoints to SQL Injection, Stored Cross-Site Scripting (XSS), missing password complexities, and insecure session defaults.
- **Hardened Environment**: `export SECURITY_MODE=secure`
  - Instantly mitigates all flaws by employing parameterized executing, deep HTML sanitization utilizing `bleach`, PBKDF2:SHA256 password hashing, and hardened HTTP-only cookies.

## 🔍 Featured Vulnerabilities
This laboratory demonstrates several industry-standard OWASP Top 10 vulnerabilities:
1. **Stored Cross-Site Scripting (XSS)**
   - **Vector:** Support ticket descriptions and Profile bios.
   - **Remediation:** Implementation of strict server-side HTML tag stripping (`bleach.clean(...)`).
2. **Unsafe Query Execution (SQLi)**
   - **Vector:** Ticket string-interpolation search queries (`LIKE '%{q}%'`).
   - **Remediation:** Standardized parameterized `execute` queries encapsulating constraints.
3. **Broken Authentication & Session Management**
   - **Vector:** Unrestricted login brute-forcing, weak password acceptances, and non-HttpOnly sessions.
   - **Remediation:** Enforced cryptographic password hashing, three-strike account lockouts, and strict Flask session flagging configurations.

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- Git

### Installation & Execution
1. **Clone the repository**
   ```bash
   git clone https://github.com/ahsan091/P1.git
   cd P1
   ```
2. **Establish the virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Seed the database**
   ```bash
   python database/init_db.py
   ```
   *Pre-seeded accounts: `admin` (`admin123`) and `client_demo` (`client123`).*

5. **Start the server**
   ```bash
   # Run in vulnerable lab mode
   export SECURITY_MODE=vulnerable
   python app.py

   # OR run securely
   # export SECURITY_MODE=secure
   # python app.py
   ```
   Navigate to `http://localhost:5000` in your browser.

## 📝 License
This project is for educational and ethical penetration testing purposes only. Licensed under the MIT License.
