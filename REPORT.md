# SecureFlow Solutions - Project Technical Report

## 1. Project Overview & Purpose
**SecureFlow Solutions** is a fictional IT consulting firm platform designed to serve as a comprehensive **Web Application Penetration Testing & Security Assessment Lab**. 

The application is built in Python using the **Flask framework**, offering a realistic Client Service Portal. It demonstrates meaningful, exploitable vulnerabilities while providing built-in remediation patterns depending on the selected "Security Mode."

---

## 2. Technical Stack
The application is built on modern, lightweight, and self-contained technologies to ensure straightforward deployment:
- **Backend Framework:** Python + Flask (v2)
- **Database:** SQLite (built-in `sqlite3`) - Zero-config, single-file database perfect for quick local testing.
- **Templating Engine:** Jinja2 (Included with Flask)
- **Styling:** Vanilla CSS3 utilizing Custom Properties (Variables) and Flexbox for a premium, lightweight, responsive UI.
- **Session Management:** Flask Signed Sessions
- **Authentication:** Custom implemented employing `werkzeug.security`
- **Output Sanitization:** `bleach` (Python module)

---

## 3. Platform Architecture & Pages
The application models a realistic SaaS layout featuring 7 primary interactive pages:
1. **Landing Page (`/`)**: Marketing homepage containing hero sections and core features.
2. **Login Page (`/login`)**: Authentication entry point.
3. **Registration Page (`/register`)**: New account creation form.
4. **Dashboard (`/dashboard`)**: Post-authentication overview displaying platform statistics and recent tickets.
5. **Support Tickets (`/tickets`, `/tickets/<id>`)**: Interface to submit, search, and view IT support requests.
6. **Profile / Account (`/profile`)**: User information management, bio editing, and password updating.
7. **Admin Panel (`/admin`)**: Administrative dashboard exposing global platform data, users, and all support tickets.

---

## 4. The "Security Mode" Toggle System
A core feature of the SecureFlow platform is the ability to toggle the entire application's security posture at run-time utilizing a single environment variable: `SECURITY_MODE`.

- **Vulnerable Mode (Default):** `export SECURITY_MODE=vulnerable`
    - Vulnerabilities are actively embedded into the application mechanics to permit successful penetration testing.
- **Secure Mode (Hardened):** `export SECURITY_MODE=secure`
    - The application employs proper defensive coding practices, input sanitization, parameterized queries, and hardened headers.

---

## 5. Vulnerability Catalog & Remediation

### Finding 1: Stored Cross-Site Scripting (XSS)
- **Severity Level:** High
- **Locations:** Support Ticket Description (`/tickets/new`) & User Bio Expansion (`/profile`)
- **Vulnerability:** User-controlled input is returned directly to the browser and interpreted as HTML. The Jinja `| safe` filter forcefully disables automatic escaping.
- **Secure Remediation:** The application executes server-side HTML sanitization utilizing `bleach.clean(...)` prior to database insertion. Only an explicit, highly conservative list of safe functional tags (`<b>`, `<i>`, etc.) is allowed.

### Finding 2: Unsafe Query Handling (SQL Injection) 
- **Severity Level:** High
- **Location:** Ticket Search Functionality (`/tickets/search?q=...`)
- **Vulnerability:** Unfiltered queries are concatenated directly into the execution string: `f"SELECT * FROM tickets WHERE title LIKE '%{q}%'"` revealing entire tables under UNION-based injection techniques.
- **Secure Remediation:** Implementation of standardized Parameterized Queries (`query = "SELECT... FROM tickets WHERE title LIKE ?", (f"%{q}%",)`) effectively isolating SQL constraints from variable data.

### Finding 3: Weak Authentication & Session Policy
- **Severity Level:** Medium
- **Locations:** Login (`/login`), Registration (`/register`), Session Manager
- **Vulnerability Matrix:**
    - *Missing Password Policy:* Accepts passwords like "123" unconditionally.
    - *No Account Lockout:* Prevents defense against localized credential stuffing and brute force iteration.
    - *Insecure Session Attributes:* Missing `HttpOnly`, `Secure`, and `SameSite` flags allowing XSS-based Session Hijacking.
- **Secure Remediation:** 
    - Enforced 8-character minimum lengths.
    - Utilizes `werkzeug.security.generate_password_hash` converting arbitrary text into PBKDF2:SHA256 configurations.
    - Three-strike lockout validation on specific profiles.
    - Correct HTTP cookie settings implemented directly inside `config.py`.

---

## 6. Operation & Execution
Executing the project involves the initialization sequence:
1. Establish virtual environment: `python3 -m venv venv && source venv/bin/activate`
2. Prepare dependencies: `pip install -r requirements.txt`
3. Generate and seed SQLite schema (users: admin / client_demo): `python database/init_db.py`
4. Spin up Flask server: `python app.py`
