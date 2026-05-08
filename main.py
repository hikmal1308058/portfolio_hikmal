import os
from flask import Flask, render_template, request, jsonify
from app.database import init_db, get_all_projects, get_all_research, save_message

app = Flask(__name__, template_folder="templates", static_folder="static")


# ─── Page Routes ────────────────────────────────────────────────────────────

@app.route("/")
def home():
    projects = get_all_projects()
    for p in projects:
        p["tags_list"] = [t.strip() for t in p["tags"].split(",")]
    return render_template("home.html", projects=projects)


@app.route("/research")
def research():
    items = get_all_research()
    for r in items:
        r["tags_list"] = [t.strip() for t in r["tags"].split(",")] if r.get("tags") else []
    return render_template("research.html", research_items=items)


@app.route("/skills")
def skills():
    return render_template("skills.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# ─── API Routes ─────────────────────────────────────────────────────────────

@app.route("/api/contact", methods=["POST"])
def api_contact():
    data = request.get_json(force=True)
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    subject = data.get("subject", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message or not subject:
        return jsonify({"success": False, "detail": "Semua field wajib diisi."}), 400

    if "@" not in email:
        return jsonify({"success": False, "detail": "Format email tidak valid."}), 400

    msg_id = save_message(name=name, email=email, subject=subject, message=message)

    return jsonify({
        "success": True,
        "message": f"Pesan Anda telah diterima! ID: {msg_id}. Saya akan menghubungi Anda segera.",
        "id": msg_id,
    })


@app.route("/api/projects")
def api_projects():
    projects = get_all_projects()
    for p in projects:
        p["tags_list"] = [t.strip() for t in p["tags"].split(",")]
    return jsonify({"projects": projects})


@app.route("/api/research")
def api_research():
    items = get_all_research()
    for r in items:
        r["tags_list"] = [t.strip() for t in r["tags"].split(",")] if r.get("tags") else []
    return jsonify({"research": items})


@app.route("/api/health")
def api_health():
    return jsonify({"status": "ok", "service": "Hikmal Portfolio API"})


# ─── Main ────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    print("✓ Database diinisialisasi")
    port = int(os.environ.get("PORT", 8000))
    debug = os.environ.get("FLASK_ENV") == "development"
    print(f"✓ Server berjalan di http://0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
