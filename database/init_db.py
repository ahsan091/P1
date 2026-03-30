import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), 'secureflow.db')

def init_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()

    # Create users table
    c.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'client',
            bio TEXT DEFAULT '',
            failed_logins INTEGER DEFAULT 0
        )
    ''')

    # Create tickets table
    c.execute('''
        CREATE TABLE tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT DEFAULT 'Medium',
            status TEXT DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Check if we should insert SECURE hashes or Vulnerable raw passwords.
    # We will initialize with secure hashes just so login works for initial test
    # (vulnerable mode will check raw matching hash strings initially if we don't hash, let's just make vulnerable assume raw strings or weak pass so we add raw text)
    admin_pass = generate_password_hash('admin123') 
    client_pass = generate_password_hash('client123')
    
    # Actually, for demonstration we will insert plain text if environment says vulnerable
    # Let's read security mode if needed, but for seed we can just seed with secure hashes and Vulnerable mode will check with werkzeug too, BUT 
    # it allows weak passwords on registration!
    
    # Seed data
    users = [
        ('admin', 'admin@secureflow.com', generate_password_hash('supersecretadmin'), 'admin', 'System Administrator.'),
        ('client_demo', 'demo@business.com', generate_password_hash('password123'), 'client', 'Test user for SecureFlow portal.')
    ]
    c.executemany('INSERT INTO users (username, email, password, role, bio) VALUES (?, ?, ?, ?, ?)', users)

    # Seed tickets
    tickets = [
        (2, 'Email Server Down', 'We cannot receive external emails since this morning.', 'High', 'Open'),
        (2, 'Need access to shared folder', 'Please grant me access to the Marketing drive.', 'Low', 'Closed')
    ]
    c.executemany('INSERT INTO tickets (user_id, title, description, priority, status) VALUES (?, ?, ?, ?, ?)', tickets)

    conn.commit()
    conn.close()
    print("Database initialized with seed data.")

if __name__ == '__main__':
    init_db()
