from flask import Flask, render_template, request
from datetime import datetime, timedelta
import random

app = Flask(__name__)

USERS_DATA = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "role": "Admin", "status": "Active", "joined": "2024-01-15"},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "role": "User", "status": "Active", "joined": "2024-02-20"},
    {"id": 3, "name": "Carol White", "email": "carol@example.com", "role": "Editor", "status": "Active", "joined": "2024-03-10"},
    {"id": 4, "name": "David Brown", "email": "david@example.com", "role": "User", "status": "Inactive", "joined": "2024-01-05"},
    {"id": 5, "name": "Emma Davis", "email": "emma@example.com", "role": "User", "status": "Active", "joined": "2024-04-12"},
]

ACTIVITY_FEED = [
    {"user": "Alice Johnson", "action": "Created new report", "time": "2 minutes ago", "type": "create"},
    {"user": "Bob Smith", "action": "Updated profile settings", "time": "15 minutes ago", "type": "update"},
    {"user": "Carol White", "action": "Published article", "time": "1 hour ago", "type": "publish"},
    {"user": "David Brown", "action": "Deleted old files", "time": "2 hours ago", "type": "delete"},
    {"user": "Emma Davis", "action": "Uploaded new images", "time": "3 hours ago", "type": "upload"},
    {"user": "Alice Johnson", "action": "Approved pending requests", "time": "5 hours ago", "type": "approve"},
]

STATS = {
    "total_users": 152,
    "active_users": 128,
    "total_revenue": 45678.90,
    "pending_tasks": 23
}

@app.route('/')
def index():
    return render_template('index.html', stats=STATS)

@app.route('/section/overview')
def overview():
    return render_template('sections/overview.html', stats=STATS, activity=ACTIVITY_FEED[:5])

@app.route('/section/users')
def users():
    return render_template('sections/users.html', users=USERS_DATA)

@app.route('/section/analytics')
def analytics():
    return render_template('sections/analytics.html')

@app.route('/section/settings')
def settings():
    return render_template('sections/settings.html')

@app.route('/user/<int:user_id>')
def user_detail(user_id):
    user = next((u for u in USERS_DATA if u['id'] == user_id), None)
    if not user:
        return "User not found", 404
    return render_template('user_detail.html', user=user)

@app.route('/user/<int:user_id>/toggle-status', methods=['POST'])
def toggle_status(user_id):
    user = next((u for u in USERS_DATA if u['id'] == user_id), None)
    if user:
        user['status'] = 'Inactive' if user['status'] == 'Active' else 'Active'
    return render_template('sections/users.html', users=USERS_DATA)

@app.route('/user/<int:user_id>/delete', methods=['DELETE'])
def delete_user(user_id):
    global USERS_DATA
    USERS_DATA = [u for u in USERS_DATA if u['id'] != user_id]
    return render_template('sections/users.html', users=USERS_DATA)

if __name__ == '__main__':
    app.run(debug=True, port=5005)