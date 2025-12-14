from flask import Flask, render_template, request, session, redirect, url_for
from flask_socketio import join_room, leave_room, send, SocketIO
import secrets
import string
from datetime import datetime

# Initialize Flask application
app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(16)
socketio = SocketIO(app)

# In-memory storage
chat_rooms = {}
user_accounts = {}

# Profile picture SVG templates
AVATAR_IMAGES = [
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="50" fill="#e74c3c"/></svg>',
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="50" fill="#3498db"/></svg>',
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="50" fill="#2ecc71"/></svg>',
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="50" fill="#9b59b6"/></svg>',
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="50" fill="#f39c12"/></svg>',
]

def create_room_code(code_length):
    """Generate a unique room code."""
    while True:
        room_code = ''.join(secrets.choice(string.ascii_uppercase) for _ in range(code_length))
        if room_code not in chat_rooms:
            return room_code

def schedule_room_cleanup(room_code):
    """Schedule deletion of empty rooms."""
    socketio.sleep(5)
    if room_code in chat_rooms and chat_rooms[room_code]["member_count"] <= 0:
        print(f"Removing empty room: {room_code}")
        del chat_rooms[room_code]

@app.route("/", methods=["POST", "GET"])
def user_login():
    """Handle user login."""
    session.clear()
    if request.method == "POST":
        username = request.form.get("name")
        user_password = request.form.get("password")

        if not username or not user_password:
            return render_template("login.html", error="Username and password are required.", name=username)

        if username not in user_accounts or user_accounts[username]["password"] != user_password:
            return render_template("login.html", error="Invalid login credentials.", name=username)

        session["name"] = username
        return redirect(url_for("room_lobby"))

    return render_template("login.html")

@app.route("/signup", methods=["POST", "GET"])
def user_signup():
    """Handle user registration."""
    if request.method == "POST":
        username = request.form.get("name")
        user_password = request.form.get("password")

        if not username or not user_password:
            return render_template("signup.html", error="Username and password are required.", name=username)

        if username in user_accounts:
            return render_template("signup.html", error="Username is already taken.", name=username)

        user_accounts[username] = {
            "password": user_password,
            "profile_pic": secrets.choice(AVATAR_IMAGES)
        }
        return redirect(url_for("user_login"))

    return render_template("signup.html")

@app.route("/lounge", methods=["POST", "GET"])
def room_lobby():
    """Handle room lobby where users can create or join rooms."""
    username = session.get("name")
    if not username:
        return redirect(url_for("user_login"))

    if request.method == "POST":
        room_code = request.form.get("code")
        should_join = request.form.get("join", False)
        should_create = request.form.get("create", False)

        if should_join != False and not room_code:
            return render_template("lounge.html", error="Room code is required to join.", user=user_accounts.get(username))

        target_room = room_code
        if should_create != False:
            target_room = create_room_code(4)
            chat_rooms[target_room] = {"member_count": 0, "messages": [], "participants": set()}
        elif room_code not in chat_rooms:
            return render_template("lounge.html", error="Room does not exist.", user=user_accounts.get(username))

        session["room"] = target_room
        return redirect(url_for("chat_room"))

    return render_template("lounge.html", user=user_accounts.get(username))

@app.route("/logout")
def user_logout():
    """Handle user logout."""
    session.clear()
    return redirect(url_for("user_login"))

@app.route("/account", methods=["GET", "POST"])
def user_account():
    """Handle user account settings."""
    if "name" not in session:
        return redirect(url_for("user_login"))

    if request.method == "POST":
        username = session["name"]
        avatar_index = int(request.form.get("profile_pic"))
        if 0 <= avatar_index < len(AVATAR_IMAGES):
            user_accounts[username]["profile_pic"] = AVATAR_IMAGES[avatar_index]
        return redirect(url_for("user_account"))

    return render_template("account.html", users=user_accounts, profile_pics=AVATAR_IMAGES)

@app.route("/room")
def chat_room():
    """Display the chat room."""
    if "name" not in session or "room" not in session or session["room"] not in chat_rooms:
        return redirect(url_for("room_lobby"))

    room_code = session.get("room")
    return render_template("room.html", code=room_code, messages=chat_rooms[room_code]["messages"])

@socketio.on("message")
def handle_message(data):
    """Handle incoming chat messages."""
    room_code = session.get("room")
    username = session.get("name")
    if room_code not in chat_rooms or username not in user_accounts:
        return

    current_time = datetime.now().strftime("%H:%M")
    message_data = {
        "name": username,
        "message": data["data"],
        "time": current_time,
        "profile_pic": user_accounts[username]["profile_pic"]
    }
    send(message_data, to=room_code)
    chat_rooms[room_code]["messages"].append(message_data)
    print(f"{username} sent: {data['data']}")

@socketio.on("connect")
def handle_connect(auth):
    """Handle user connection to a room."""
    room_code = session.get("room")
    username = session.get("name")
    if not room_code or not username or username not in user_accounts:
        return
    if room_code not in chat_rooms:
        leave_room(room_code)
        return
    
    if username in chat_rooms[room_code]["participants"]:
        return False

    join_room(room_code)
    current_time = datetime.now().strftime("%H:%M")
    send({
        "name": username,
        "message": "joined the chat",
        "time": current_time,
        "profile_pic": user_accounts[username]["profile_pic"]
    }, to=room_code)
    chat_rooms[room_code]["member_count"] += 1
    chat_rooms[room_code]["participants"].add(username)
    print(f"{username} connected to room {room_code}")

@socketio.on("disconnect")
def handle_disconnect():
    """Handle user disconnection."""
    room_code = session.get("room")
    username = session.get("name")

    if not room_code or not username or username not in user_accounts:
        return

    leave_room(room_code)

    if room_code in chat_rooms:
        chat_rooms[room_code]["member_count"] -= 1
        chat_rooms[room_code]["participants"].discard(username)
        if chat_rooms[room_code]["member_count"] <= 0:
            socketio.start_background_task(schedule_room_cleanup, room_code)
    
    current_time = datetime.now().strftime("%H:%M")
    send({
        "name": username,
        "message": "left the chat",
        "time": current_time,
        "profile_pic": user_accounts[username]["profile_pic"]
    }, to=room_code)
    print(f"{username} disconnected from room {room_code}")

@socketio.on("leave")
def handle_leave_room(data):
    """Handle explicit room leave."""
    room_code = session.get("room")
    username = session.get("name")

    if not room_code or not username or username not in user_accounts:
        session.clear()
        return

    leave_room(room_code)
    user_avatar = user_accounts[username]["profile_pic"]

    if room_code in chat_rooms:
        chat_rooms[room_code]["member_count"] -= 1
        chat_rooms[room_code]["participants"].discard(username)
        if chat_rooms[room_code]["member_count"] <= 0:
            del chat_rooms[room_code]
    
    current_time = datetime.now().strftime("%H:%M")
    send({
        "name": username,
        "message": "left the chat",
        "time": current_time,
        "profile_pic": user_avatar
    }, to=room_code)
    print(f"{username} left room {room_code}")
    session.clear()

if __name__ == "__main__":
    socketio.run(app, debug=True, allow_unsafe_werkzeug=True)
