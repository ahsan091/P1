from flask import Blueprint, render_template
from utils.auth import admin_required
from utils.db import get_db

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
@admin_required
def index():
    db = get_db()
    users = db.execute('SELECT id, username, email, role, failed_logins FROM users').fetchall()
    tickets = db.execute('SELECT t.id, t.title, t.status, u.username FROM tickets t JOIN users u ON t.user_id = u.id').fetchall()
    
    return render_template('admin.html', users=users, tickets=tickets)
