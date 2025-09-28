# from flask import Flask, request, jsonify, render_template
# from flask_cors import CORS
# from pymongo import MongoClient
# from werkzeug.security import generate_password_hash, check_password_hash
# import datetime

# app = Flask(__name__)
# CORS(app)

# # MongoDB connection
# try:
#     client = MongoClient("mongodb://localhost:27017/")
#     db = client["registration"]
#     users = db["users"]
#     print("✅ MongoDB Connected")
# except Exception as e:
#     print("❌ MongoDB connection error:", e)

# @app.route("/")
# def register():
#     return render_template("register.html")

# @app.route("/login1")
# def login_page():
#     return render_template("login1.html")





# @app.route("/register", methods=["POST"])
# def register():
#     data = request.get_json()
#     fullname = data.get("fullname")
#     email = data.get("email")
#     password = data.get("password")
#     confirm = data.get("confirm")

#     if not all([fullname, email, password, confirm]):
#         return jsonify({"message": "All fields are required."}), 400

#     if password != confirm:
#         return jsonify({"message": "Passwords do not match."}), 400

#     if users.find_one({"email": email}):
#         return jsonify({"message": "Email already exists."}), 409

#     hashed_password = generate_password_hash(password)

#     user_data = {
#         "fullname": fullname,
#         "email": email,
#         "password": hashed_password,
#         "created_at": datetime.datetime.utcnow()
#     }

#     users.insert_one(user_data)
#     return jsonify({"message": "Registration successful!"}), 201

# @app.route('/login', methods=['POST'])
# def login():
#     data = request.json
#     email = data.get('email')
#     password = data.get('password')

#     user = users.find_one({"email": email})
#     if not user:
#         return jsonify({"message": "User not found"}), 404
#     elif not check_password_hash(user["password"], password):
#         return jsonify({"message": "Incorrect password"}), 401
#     else:
#         return jsonify({"message": "Login successful", "user_id": str(user["_id"])}), 200

# if __name__ == "__main__":
#     app.run(debug=True)



from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
import datetime

app = Flask(__name__)
CORS(app)

# MongoDB connection
try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["admin"]
    users = db["users"]
    print("✅ MongoDB Connected")
except Exception as e:
    print("❌ MongoDB connection error:", e)


@app.route("/")
def homepage():
    return render_template("homepage.html.html")


@app.route("/career")
def career_counselling():
    return render_template("Career_Counselling.html")

@app.route("/psychological")
def psychological_development():
    return render_template("psychological_counseling.html")

@app.route("/Personality")
def personality_development():
    return render_template("Personality_Development.html")

@app.route("/services")
def services_page():
    return render_template("service12.html")

@app.route('/services/sc_stream')
def sc_stream():
    return render_template('sc_stream.html')

@app.route('/services/Polytechnic')
def Polytechnic1():
    return render_template('polytechnic.html')

@app.route('/services/commerce')
def commerce():
    return render_template('cm_stream.html')

@app.route('/services/arts')
def arts():
    return render_template('arts.html')

@app.route('/services/ITI')
def ITI():
    return render_template('ITI.html')

# @app.route("/about_us")
# def about_page():
#     return render_template("about_us.html")

@app.route("/contact")
def contact_page():
    return render_template("contact_page.html")


# Serve register.html on root path
@app.route("/register")
def register_page():
    return render_template("register.html")

# Serve login1.html on /login1 path
@app.route("/login1")
def login_page():
    return render_template("login1.html")

# Handle registration data
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    fullname = data.get("fullname")
    email = data.get("email")
    password = data.get("password")
    confirm = data.get("confirm")

    if not all([fullname, email, password, confirm]):
        return jsonify({"message": "All fields are required."}), 400

    if password != confirm:
        return jsonify({"message": "Passwords do not match."}), 400

    if users.find_one({"email": email}):
        return jsonify({"message": "Email already exists."}), 409

    hashed_password = generate_password_hash(password)

    user_data = {
        "fullname": fullname,
        "email": email,
        "password": hashed_password,
        "created_at": datetime.datetime.utcnow()
    }

    users.insert_one(user_data)
    return jsonify({"message": "Registration successful!"}), 201

# Handle login data
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    user = users.find_one({"email": email})
    if not user:
        return jsonify({"message": "User not found"}), 404
    elif not check_password_hash(user["password"], password):
        return jsonify({"message": "Incorrect password"}), 401
    else:
        return jsonify({"message": "Login successful", "user_id": str(user["_id"])}), 200

if __name__ == "__main__":
    app.run(debug=True)

