# SecureFlow Security Modes

This application has two modes to demonstrate web vulnerabilities and their remediations.

## Switching Modes
Set the `SECURITY_MODE` environment variable before running the application:

```bash
# Run in vulnerable mode (DEFAULT)
export SECURITY_MODE=vulnerable
python app.py

# Run in secure mode
export SECURITY_MODE=secure
python app.py
```

## Vulnerabilities Demonstrated

1. **Stored XSS**
   - Location: Support Tickets descriptions and Profile bio
   - Vulnerable mode: User inputs are rendered raw (`| safe` filter in Jinja).
   - Secure mode: Outputs are auto-escaped and server-side sanitized using `bleach`.

2. **Unsafe Query Handling (SQL Injection risks)**
   - Location: Search/filter for tickets
   - Vulnerable mode: Uses string interpolation `f"SELECT... LIKE '%{q}%'"`
   - Secure mode: Uses parameterized queries `execute("... LIKE ?", (f"%{q}%",))`

3. **Weak Authentication & Session**
   - Location: Auth mechanisms
   - Vulnerable mode: No password complexity, missing HTTPOnly/Secure cookie flags, no lockout on failed logins.
   - Secure mode: Hashed passwords (PBKDF2 SHA256), secure cookies enforced, bad login limits.
