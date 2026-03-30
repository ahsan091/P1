from flask import Blueprint, render_template, session
from utils.auth import login_required
from utils.db import get_db

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def index():
    db = get_db()
    
    if session.get('role') == 'admin':
        # Admin gets global stats
        tickets = db.execute(
            'SELECT t.*, u.username FROM tickets t JOIN users u ON t.user_id = u.id ORDER BY t.created_at DESC LIMIT 5'
        ).fetchall()
        tickets_count = db.execute('SELECT COUNT(*) FROM tickets').fetchone()[0]
    else:
        # Client gets their own stats
        tickets = db.execute(
            'SELECT * FROM tickets WHERE user_id = ? ORDER BY created_at DESC LIMIT 5',
            (session['user_id'],)
        ).fetchall()
        tickets_count = db.execute('SELECT COUNT(*) FROM tickets WHERE user_id = ?', (session['user_id'],)).fetchone()[0]
        
    return render_template('dashboard.html', tickets=tickets, tickets_count=tickets_count)
