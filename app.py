from flask import Flask, render_template, request, session, redirect, url_for, send_file, jsonify
import sqlite3, pickle, numpy as np, os, io
from datetime import datetime
from modules.weather import get_weather
from modules.soil_health import calculate_health_score, get_status
from modules.profit_calculator import calculate_profit, CROP_DATA
from modules.fertilizer import recommend_fertilizer
from modules.pest_data import PEST_DATA
from modules.crop_calendar_data import crop_calendar
from modules.soil_service import get_mock_soil_data
from modules.market_prices import get_crop_price
from modules.disease_detector import predict_disease
from modules.disease_info import get_disease_info
from modules.chatbot_engine import get_chat_response
from modules.farmer_profile import save_history, get_farmer, get_history
from fpdf import FPDF

app = Flask(__name__)
app.secret_key = "crop_secret_key_2024"

DB = "crop_app.db"

# ── DB INIT ──────────────────────────────────────────────────────────────────
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        email TEXT,
        phone TEXT
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        N REAL, P REAL, K REAL, pH REAL,
        temperature REAL, humidity REAL, rainfall REAL,
        predicted_crop TEXT,
        accuracy REAL
    )""")
    conn.commit(); conn.close()

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def load_model():
    if os.path.exists("model.pkl"):
        return pickle.load(open("model.pkl","rb"))
    return None

# ── HOME ─────────────────────────────────────────────────────────────────────
@app.route("/")
def home():
    return render_template("home.html", user=session.get("username"))

# ── REGISTER ─────────────────────────────────────────────────────────────────
@app.route("/register", methods=["GET","POST"])
def register():
    msg = ""
    if request.method == "POST":
        u = request.form["username"]; p = request.form["password"]
        e = request.form.get("email",""); ph = request.form.get("phone","")
        conn = get_db()
        try:
            conn.execute("INSERT INTO users (username,password,email,phone) VALUES (?,?,?,?)",(u,p,e,ph))
            conn.commit(); msg = "Registration successful! Please login."
        except: msg = "Username already exists."
        finally: conn.close()
    return render_template("register.html", msg=msg)

# ── LOGIN ─────────────────────────────────────────────────────────────────────
@app.route("/login", methods=["GET","POST"])
def login():
    msg = ""
    if request.method == "POST":
        u = request.form["username"]; p = request.form["password"]
        conn = get_db()
        row = conn.execute("SELECT * FROM users WHERE username=? AND password=?",(u,p)).fetchone()
        conn.close()
        if row:
            session["user_id"] = row["id"]; session["username"] = row["username"]
            return redirect(url_for("input_values"))
        else: msg = "Invalid credentials."
    return render_template("login.html", msg=msg)

# ── LOGOUT ────────────────────────────────────────────────────────────────────
@app.route("/logout")
def logout():
    session.clear(); return redirect(url_for("home"))

# ── INPUT VALUES ──────────────────────────────────────────────────────────────
@app.route("/input", methods=["GET","POST"])
def input_values():
    if "user_id" not in session: return redirect(url_for("login"))
    if request.method == "POST":
        for f in ["N","P","K","ph","temperature","humidity","rainfall"]:
            session[f] = float(request.form[f])
        return redirect(url_for("predict"))
    return render_template("input.html")

# ── PREDICT ───────────────────────────────────────────────────────────────────
@app.route("/predict")
def predict():
    if "user_id" not in session: return redirect(url_for("login"))
    model = load_model()
    N=session.get("N",0); P=session.get("P",0); K=session.get("K",0)
    ph=session.get("ph",7); temp=session.get("temperature",25)
    hum=session.get("humidity",60); rain=session.get("rainfall",100)

    if model:
        feat = np.array([[N,P,K,temp,hum,ph,rain]])
        crop = model.predict(feat)[0]
        probas = model.predict_proba(feat)[0]
        acc = round(float(np.max(probas))*100, 1)
    else:
        # Demo mode when no model.pkl present
        crop = "Rice"; acc = 91.5

    session["predicted_crop"] = crop; session["accuracy"] = acc
    conn = get_db()
    conn.execute("""INSERT INTO predictions
        (user_id,date,N,P,K,pH,temperature,humidity,rainfall,predicted_crop,accuracy)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
        (session["user_id"], datetime.now().strftime("%d-%m-%Y %H:%M"),
         N,P,K,ph,temp,hum,rain,crop,acc))
    conn.commit(); conn.close()
    try:
        save_history(session["user_id"], "crop_prediction", crop)
    except Exception:
        pass
    return render_template("predict.html", crop=crop, acc=acc)

# ── MODULE 1 — WEATHER ────────────────────────────────────────────────────────
@app.route("/weather")
def weather():
    if "user_id" not in session: return redirect(url_for("login"))
    data = get_weather()
    crop = session.get("predicted_crop","Rice")
    try:
        save_history(session["user_id"], "weather_check", f"{data['temp']}°C, {data['humidity']}%")
    except Exception:
        pass
    return render_template("weather.html", weather=data, crop=crop)

# ── MODULE 2 — SOIL DASHBOARD ─────────────────────────────────────────────────
@app.route("/soil-dashboard")
def soil_dashboard():
    if "user_id" not in session: return redirect(url_for("login"))
    N=session.get("N",0); P=session.get("P",0); K=session.get("K",0)
    ph=session.get("ph",7); hum=session.get("humidity",60)
    rain=session.get("rainfall",100)
    score = calculate_health_score(N,P,K,ph,hum,rain)
    statuses = {
        "N": get_status(N,20,100), "P": get_status(P,10,60),
        "K": get_status(K,10,200), "pH": get_status(ph,5.5,7.5),
        "humidity": get_status(hum,30,80), "rainfall": get_status(rain,50,300)
    }
    return render_template("soil_dashboard.html",
        N=N,P=P,K=K,ph=ph,hum=hum,rain=rain,score=score,statuses=statuses)

# ── MODULE 3 — PROFIT CALCULATOR ──────────────────────────────────────────────
@app.route("/profit", methods=["GET","POST"])
def profit():
    if "user_id" not in session: return redirect(url_for("login"))
    result = None; crop = session.get("predicted_crop","Rice"); acres = 1.0
    if request.method == "POST":
        crop = request.form["crop"]; acres = float(request.form["acres"])
        result = calculate_profit(crop, acres)
    return render_template("profit.html", result=result,
        crop=crop, acres=acres, crops=list(CROP_DATA.keys()))

# ── MODULE 4 — FERTILIZER ─────────────────────────────────────────────────────
@app.route("/fertilizer")
def fertilizer():
    if "user_id" not in session: return redirect(url_for("login"))
    crop = session.get("predicted_crop","Rice")
    N=session.get("N",0); P=session.get("P",0); K=session.get("K",0)
    recs = recommend_fertilizer(crop,N,P,K)
    return render_template("fertilizer.html", recs=recs, crop=crop)

# ── MODULE 5 — PEST ALERT ─────────────────────────────────────────────────────
@app.route("/pest-alert")
def pest_alert():
    if "user_id" not in session: return redirect(url_for("login"))
    crop = session.get("predicted_crop","rice").lower()
    pests = PEST_DATA.get(crop, PEST_DATA["rice"])
    return render_template("pest_alert.html", pests=pests, crop=crop.title())

# ── MODULE 6 — CROP COMPARISON ────────────────────────────────────────────────
@app.route("/compare")
def compare():
    if "user_id" not in session: return redirect(url_for("login"))
    model = load_model()
    N=session.get("N",0); P=session.get("P",0); K=session.get("K",0)
    ph=session.get("ph",7); temp=session.get("temperature",25)
    hum=session.get("humidity",60); rain=session.get("rainfall",100)

    if model:
        feat = np.array([[N,P,K,temp,hum,ph,rain]])
        probas = model.predict_proba(feat)[0]
        classes = model.classes_
        top3_idx = np.argsort(probas)[::-1][:3]
        top3 = [{"crop":classes[i],"score":round(probas[i]*100,1)} for i in top3_idx]
    else:
        top3 = [{"crop":"Rice","score":92.0},{"crop":"Maize","score":74.0},{"crop":"Groundnut","score":61.0}]
    return render_template("compare.html", top3=top3)

# ── MODULE 8 — CROP CALENDAR ──────────────────────────────────────────────────
@app.route("/crop-calendar/<crop_name>")
def crop_calendar_route(crop_name):
    if "user_id" not in session: return redirect(url_for("login"))
    # The dictionary uses Title Case for keys (e.g., "Rice")
    crop_info = crop_calendar.get(crop_name.title())
    return render_template("crop_calendar.html", crop_name=crop_name.title(), crop_info=crop_info)

# ── MODULE 9 — SOIL MAP ───────────────────────────────────────────────────────
@app.route("/soil-map")
def soil_map():
    if "user_id" not in session: return redirect(url_for("login"))
    return render_template("soil_map.html")

@app.route("/get-location-data", methods=["POST"])
def get_location_data():
    if "user_id" not in session: return jsonify({"error": "Unauthorized"}), 401
    data = request.json
    lat = data.get("latitude")
    lon = data.get("longitude")
    soil_data = get_mock_soil_data(lat, lon)
    try:
        save_history(session["user_id"], "soil_map_check", f"Lat: {lat}, Lon: {lon}")
    except Exception:
        pass
    return jsonify(soil_data)

# ── MODULE 10 — MARKET PRICES ─────────────────────────────────────────────────
@app.route("/market-price/<crop>")
def market_price(crop):
    if "user_id" not in session: return redirect(url_for("login"))
    price_data = get_crop_price(crop)
    try:
        save_history(session["user_id"], "market_price", crop)
    except Exception:
        pass
    return render_template("market_price.html", crop=crop, price=price_data)

# ── MODULE 11 — DISEASE DETECTION ─────────────────────────────────────────────
@app.route("/disease-detection", methods=["GET", "POST"])
def disease_detection():
    if "user_id" not in session: return redirect(url_for("login"))
    if request.method == "POST":
        if "file" not in request.files:
            return redirect(request.url)
        file = request.files["file"]
        if file.filename == "":
            return redirect(request.url)
        # Mock prediction based on filename
        result = predict_disease(file.filename)
        info = get_disease_info(result["disease"])
        try:
            save_history(session["user_id"], "disease_scan", result["disease"])
        except Exception:
            pass
        return render_template("disease_detection.html", result=result, info=info, filename=file.filename)
    return render_template("disease_detection.html")

# ── MODULE 12 — FARMER CHATBOT ────────────────────────────────────────────────
@app.route("/farmer-chatbot", methods=["GET", "POST"])
def farmer_chatbot():
    if "user_id" not in session: return redirect(url_for("login"))
    if request.method == "POST":
        user_msg = request.form.get("message")
        if not user_msg and request.json:
            user_msg = request.json.get("message")
        crop_ctx = session.get("predicted_crop")
        response = get_chat_response(user_msg, crop_context=crop_ctx)
        try:
            save_history(session["user_id"], "chatbot_query", user_msg)
        except Exception:
            pass
        return jsonify({"response": response})
    return render_template("chatbot.html")

# ── MODULE 13 — FARMER PROFILE & HISTORY ──────────────────────────────────────
@app.route("/farmer-profile")
def farmer_profile():
    if "user_id" not in session: return redirect(url_for("login"))
    farmer = get_farmer(session["user_id"])
    if not farmer:
        # Create a dummy profile for the logged in user if not exists
        from modules.farmer_profile import create_farmer
        create_farmer(session.get("username", "Farmer"), 35, "Unknown", 5.0, "Loamy", "Rice")
        farmer = get_farmer(session["user_id"])
    history = get_history(session["user_id"])
    return render_template("farmer_profile.html", farmer=farmer, history=history)

@app.route("/farmer-history")
def farmer_history_route():
    if "user_id" not in session: return redirect(url_for("login"))
    history = get_history(session["user_id"])
    return render_template("farmer_history.html", history=history)

# ── MODULE 7 — HISTORY ────────────────────────────────────────────────────────
@app.route("/history")
def history():
    if "user_id" not in session: return redirect(url_for("login"))
    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM predictions WHERE user_id=? ORDER BY id DESC",(session["user_id"],)
    ).fetchall(); conn.close()
    return render_template("history.html", predictions=rows)

@app.route("/download-report/<int:pred_id>")
def download_report(pred_id):
    if "user_id" not in session: return redirect(url_for("login"))
    conn = get_db()
    row = conn.execute("SELECT * FROM predictions WHERE id=?",(pred_id,)).fetchone()
    conn.close()
    if not row: return "Not found", 404

    pdf = FPDF()
    pdf.add_page()
    pdf.set_fill_color(34,139,86)
    pdf.rect(0,0,210,30,"F")
    pdf.set_text_color(255,255,255)
    pdf.set_font("Arial","B",18)
    pdf.set_y(10); pdf.cell(0,10,"🌾 Crop Recommendation Report",ln=True,align="C")
    pdf.set_text_color(0,0,0); pdf.set_y(38)
    pdf.set_font("Arial","B",13)
    pdf.set_fill_color(230,245,235)
    pdf.cell(0,9,f"  Recommended Crop: {row['predicted_crop']}",ln=True,fill=True)
    pdf.ln(3)
    pdf.set_font("Arial","",12)
    fields = [("Date",row['date']),("Accuracy",f"{row['accuracy']}%"),
              ("Nitrogen (N)",row['N']),("Phosphorus (P)",row['P']),
              ("Potassium (K)",row['K']),("pH",row['pH']),
              ("Temperature",f"{row['temperature']} °C"),
              ("Humidity",f"{row['humidity']} %"),("Rainfall",f"{row['rainfall']} mm")]
    for label,val in fields:
        pdf.set_fill_color(248,248,248)
        pdf.cell(70,9,f"  {label}",border="B",fill=True)
        pdf.cell(0,9,f"  {val}",border="B",ln=True)
    pdf.ln(6)
    pdf.set_font("Arial","I",10)
    pdf.set_text_color(120,120,120)
    pdf.cell(0,8,"Generated by Crop Recommendation System",ln=True,align="C")

    buf = io.BytesIO(pdf.output())
    buf.seek(0)
    return send_file(buf,as_attachment=True,
        download_name=f"crop_report_{pred_id}.pdf",mimetype="application/pdf")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
