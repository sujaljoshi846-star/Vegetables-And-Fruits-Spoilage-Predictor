from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from db import get_db_connection
import traceback
from datetime import datetime

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return render_template("1.html")


# Health check
@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"status": "ok"})

# Register User
@app.route("/register", methods=["POST"])
def register():
    # Safe JSON parse
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"error": "Invalid JSON body"}), 400
        email = data.get("email")
        password = data.get("password")
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (%s, %s)",
            (email, password)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "User registered successfully"})
    except Exception as e:
        print("[register] DB error:", e)
        try:
            cursor.close()
        except:
            pass
        try:
            conn.close()
        except:
            pass
        # Dev fallback: allow a test user to register locally
        if email == "test@example.com" and password == "test":
            return jsonify({"message": "User registered (dev fallback)"})
        return jsonify({"error": "User already exists or DB error"}), 400


# Login User
@app.route("/login", methods=["POST"])
def login():
    # Parse JSON safely and log raw body on failure
    try:
        data = request.get_json(silent=True)
        if not data:
            raw = request.get_data(as_text=True)
            print("[login] Invalid JSON body:", raw)
            return jsonify({"error": "Invalid JSON body"}), 400
        email = data.get("email")
        password = data.get("password")
    except Exception as e:
        print("[login] JSON parse error:", e)
        return jsonify({"error": "Invalid JSON"}), 400

    # Validate input
    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    # Query DB with error handling
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )
        user = cursor.fetchone()
    except Exception as e:
        print("[login] DB error:", e)
        try:
            cursor.close()
        except:
            pass
        try:
            conn.close()
        except:
            pass
        # Fallback for local development when DB is not available
        if email == "test@example.com" and password == "test":
            return jsonify({
                "message": "Login successful (dev fallback)",
                "user": {"id": 1, "email": email}
            })
        return jsonify({"error": "Server error"}), 500

    try:
        cursor.close()
        conn.close()
    except:
        pass

    if user:
        return jsonify({
            "message": "Login successful",
            "user": {"id": user["id"], "email": user["email"]}
        })
    else:
        return jsonify({"error": "Invalid email or password"}), 401


# Prediction Endpoint (Dummy logic)
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"error": "Invalid JSON body"}), 400
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400

    freshness_score = 85
    shelf_life = 4
    recommendation = "Store in refrigerator"

    user_id = data.get("user_id")
    if not user_id:
        # allow using email for dev convenience
        user_id = data.get("email")

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO predictions (user_id, freshness_score, shelf_life, recommendation) VALUES (%s, %s, %s, %s)",
            (user_id, freshness_score, shelf_life, recommendation)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({
            "freshness_score": freshness_score,
            "shelf_life": shelf_life,
            "recommendation": recommendation
        })
    except Exception as e:
        print("[predict] DB error:", e)
        try:
            cursor.close()
        except:
            pass
        try:
            conn.close()
        except:
            pass
        # Dev fallback response so frontend testing works without DB
        return jsonify({
            "freshness_score": freshness_score,
            "shelf_life": shelf_life,
            "recommendation": recommendation,
            "note": "dev fallback - DB unavailable"
        })


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)


@app.errorhandler(Exception)
def handle_exception(e):
    # Log full traceback to server console
    traceback.print_exc()
    # Also append traceback to a file for capture
    try:
        with open("error.log", "a", encoding="utf-8") as f:
            f.write(f"--- {datetime.utcnow().isoformat()} UTC ---\n")
            f.write(traceback.format_exc())
            f.write("\n\n")
    except Exception:
        pass
    return jsonify({"error": "Internal server error"}), 500
