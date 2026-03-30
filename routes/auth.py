from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from utils.db import get_db
from config import SECURITY_MODE

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()

        if user:
            # Check password based on security mode
            if SECURITY_MODE == 'secure':
                if user['failed_logins'] >= 3:
                    flash('Account locked due to multiple failed login attempts.', 'danger')
                    return render_template('login.html')
                
                if check_password_hash(user['password'], password):
                    db.execute('UPDATE users SET failed_logins = 0 WHERE id = ?', (user['id'],))
                    db.commit()
                    session.clear()
                    session['user_id'] = user['id']
                    session['username'] = user['username']
                    session['role'] = user['role']
                    flash('Login successful!', 'success')
                    return redirect(url_for('dashboard.index'))
                else:
                    db.execute('UPDATE users SET failed_logins = failed_logins + 1 WHERE id = ?', (user['id'],))
                    db.commit()
                    flash('Invalid username or password.', 'danger')
            else:
                # Vulnerable mode: No lockout, allows plain text comparison or bad hash compare
                # For demo purposes, we'll assume passwords are plain text in DB in vulnerable mode, 
                # or check hashed without restricting failures
                if check_password_hash(user['password'], password) or user['password'] == password:
                    session.clear()
                    session['user_id'] = user['id']
                    session['username'] = user['username']
                    session['role'] = user['role']
                    flash('Login successful!', 'success')
                    return redirect(url_for('dashboard.index'))
                else:
                    flash('Invalid username or password.', 'danger')
        else:
            flash('Invalid username or password.', 'danger')

    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        db = get_db()
        
        # Super simple check for demo
        user_exists = db.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email)).fetchone()
        
        if user_exists:
            flash('Username or email already exists.', 'danger')
            return render_template('register.html')
            
        if SECURITY_MODE == 'secure':
            if len(password) < 8:
                flash('Password must be at least 8 characters long.', 'danger')
                return render_template('register.html')
            
            hashed_password = generate_password_hash(password)
        else:
            # Vulnerable mode: No password policy, stores as plain text
            hashed_password = password

        db.execute(
            'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
            (username, email, hashed_password)
        )
        db.commit()

        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('landing'))
