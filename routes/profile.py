from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from utils.auth import login_required
from utils.db import get_db
from utils.security import sanitize_html
from werkzeug.security import generate_password_hash
from config import SECURITY_MODE

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def index():
    db = get_db()
    
    if request.method == 'POST':
        bio = request.form['bio']
        
        bio_clean = sanitize_html(bio)
        
        db.execute('UPDATE users SET bio = ? WHERE id = ?', (bio_clean, session['user_id']))
        db.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile.index'))
        
    user = db.execute('SELECT username, email, bio FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    return render_template('profile.html', user=user)

@profile_bp.route('/profile/password', methods=['POST'])
@login_required
def update_password():
    new_password = request.form['new_password']
    
    if SECURITY_MODE == 'secure' and len(new_password) < 8:
        flash('Password must be at least 8 characters long.', 'danger')
        return redirect(url_for('profile.index'))
        
    db = get_db()
    
    if SECURITY_MODE == 'secure':
        password_to_store = generate_password_hash(new_password)
    else:
        password_to_store = new_password
        
    db.execute('UPDATE users SET password = ? WHERE id = ?', (password_to_store, session['user_id']))
    db.commit()
    
    flash('Password updated successfully!', 'success')
    return redirect(url_for('profile.index'))
