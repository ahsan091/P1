from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from utils.auth import login_required
from utils.db import get_db
from utils.security import sanitize_html
from config import SECURITY_MODE

tickets_bp = Blueprint('tickets', __name__)

@tickets_bp.route('/tickets')
@login_required
def index():
    db = get_db()
    tickets = db.execute(
        'SELECT * FROM tickets WHERE user_id = ? ORDER BY created_at DESC',
        (session['user_id'],)
    ).fetchall()
    return render_template('tickets.html', tickets=tickets)

@tickets_bp.route('/tickets/new', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        priority = request.form['priority']
        
        # Apply server-side sanitization explicitly based on security configuration
        description_clean = sanitize_html(description)
        
        db = get_db()
        db.execute(
            'INSERT INTO tickets (user_id, title, description, priority) VALUES (?, ?, ?, ?)',
            (session['user_id'], title, description_clean, priority)
        )
        db.commit()
        
        flash('Support ticket submitted successfully.', 'success')
        return redirect(url_for('tickets.index'))
        
    return render_template('ticket_new.html')

@tickets_bp.route('/tickets/<int:id>')
@login_required
def view(id):
    db = get_db()
    # Ensure they can only view their own tickets, unless admin
    if session.get('role') == 'admin':
        ticket = db.execute('SELECT * FROM tickets WHERE id = ?', (id,)).fetchone()
    else:
        ticket = db.execute('SELECT * FROM tickets WHERE id = ? AND user_id = ?', (id, session['user_id'])).fetchone()
        
    if not ticket:
        flash('Ticket not found or you do not have permission to view it.', 'danger')
        return redirect(url_for('tickets.index'))

    # The template 'ticket_detail.html' will handle the output rendering vulnerability (XSS via | safe)
    return render_template('ticket_detail.html', ticket=ticket)

@tickets_bp.route('/tickets/search')
@login_required
def search():
    q = request.args.get('q', '')
    db = get_db()
    
    if SECURITY_MODE == 'secure':
        # Parameterized Query
        if session.get('role') == 'admin':
            query = "SELECT * FROM tickets WHERE title LIKE ? OR description LIKE ?"
            results = db.execute(query, (f"%{q}%", f"%{q}%")).fetchall()
        else:
            query = "SELECT * FROM tickets WHERE user_id = ? AND (title LIKE ? OR description LIKE ?)"
            results = db.execute(query, (session['user_id'], f"%{q}%", f"%{q}%")).fetchall()
    else:
        # Vulnerable String Interpolation
        if session.get('role') == 'admin':
            query = f"SELECT * FROM tickets WHERE title LIKE '%{q}%' OR description LIKE '%{q}%'"
            try:
                results = db.execute(query).fetchall()
            except Exception as e:
                flash(f"Database error: {str(e)}", "danger")
                results = []
        else:
            query = f"SELECT * FROM tickets WHERE user_id = {session['user_id']} AND (title LIKE '%{q}%' OR description LIKE '%{q}%')"
            try:
                results = db.execute(query).fetchall()
            except Exception as e:
                flash(f"Database error: {str(e)}", "danger")
                results = []
                
    return render_template('tickets.html', tickets=results, search_query=q)
