import os, json, sqlite3, secrets, re, math
from pathlib import Path
from flask import Flask, request, session, jsonify, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash

ROOT = Path(__file__).resolve().parent
DATA = Path(os.getenv("PRIME_DATA_DIR", str(ROOT / "data")))
DATA.mkdir(parents=True, exist_ok=True)
app = Flask(__name__, static_folder=None)
key = os.getenv("SECRET_KEY")
if not key:
    keyfile = DATA / ".session-key"
    try:
        with keyfile.open("x") as f:
            f.write(secrets.token_hex(32))
        keyfile.chmod(0o600)
    except FileExistsError:
        pass
    key = keyfile.read_text().strip()
app.config.update(SECRET_KEY=key, MAX_CONTENT_LENGTH=2_100_000,
    SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE", "0") == "1")
DB = DATA / "primewars.sqlite3"

def connect():
    c = sqlite3.connect(DB, timeout=15)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    return c

with connect() as c:
    c.executescript("""
    CREATE TABLE IF NOT EXISTS players (
      id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL,
      password TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS saves (
      player_id INTEGER PRIMARY KEY REFERENCES players(id),
      payload TEXT NOT NULL, updated TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)

@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")

@app.get("/health")
def health():
    return jsonify(ok=True, version="0.5")

@app.get("/api/game-info")
def game_info():
    return jsonify(name="PRIME WARS", version="0.5",
        modes=["campaign", "survival", "sandbox"],
        engine="HTML5 Canvas", server="Python Flask",
        multiplayer=False)

@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "same-origin"
    if request.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store"
    return response

@app.get("/api/me")
def me():
    return jsonify(username=session.get("username"))

@app.post("/api/register")
def register():
    d = request.get_json(silent=True) or {}
    if not isinstance(d, dict): return jsonify(error="Dados inválidos"), 400
    name, pwd = d.get("username"), d.get("password")
    if not isinstance(name,str) or not re.fullmatch(r"[A-Za-z0-9_]{3,24}",name) or not isinstance(pwd,str) or not 8<=len(pwd)<=128:
        return jsonify(error="Usuário: 3–24 letras, números ou _. Senha: 8–128 caracteres."),400
    try:
        with connect() as c:
            cur=c.execute("INSERT INTO players(username,password) VALUES (?,?)",(name.lower(),generate_password_hash(pwd)))
            uid=cur.lastrowid
    except sqlite3.IntegrityError:
        return jsonify(error="Nome indisponível"),409
    session.clear()
    session.update(uid=uid,username=name.lower())
    return jsonify(username=name.lower()),201

@app.post("/api/login")
def login():
    d=request.get_json(silent=True) or {}
    if not isinstance(d,dict): return jsonify(error="Dados inválidos"),400
    name,pwd=d.get("username"),d.get("password")
    if not isinstance(name,str) or not isinstance(pwd,str) or len(pwd)>128 or len(name)>24:
        return jsonify(error="Credenciais inválidas"),401
    with connect() as c:
        row=c.execute("SELECT * FROM players WHERE username=?",(name.lower(),)).fetchone()
    if not row or not check_password_hash(row["password"],pwd):
        return jsonify(error="Credenciais inválidas"),401
    session.clear()
    session.update(uid=row["id"],username=row["username"])
    return jsonify(username=row["username"])

@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify(ok=True)

@app.route("/api/save", methods=["GET","PUT"])
def save():
    uid=session.get("uid")
    if not uid: return jsonify(error="Entre na sua conta"),401
    if request.method=="GET":
        with connect() as c:
            row=c.execute("SELECT payload,updated FROM saves WHERE player_id=?",(uid,)).fetchone()
        return jsonify(save=json.loads(row["payload"]) if row else None,updated=row["updated"] if row else None)
    data=request.get_json(silent=True)
    if not isinstance(data,dict) or data.get("v")!=1 or not isinstance(data.get("b"),list) or not isinstance(data.get("u"),list) or not isinstance(data.get("r"),list) or len(data["r"])!=4:
        return jsonify(error="Progresso inválido"),400
    if any(type(v) not in (int,float) or not math.isfinite(v) or v<0 for v in data["r"]):
        return jsonify(error="Recursos inválidos"),400
    if type(data.get("sector")) is not int or not 1<=data["sector"]<=5:
        return jsonify(error="Setor inválido"),400
    if data.get("mode","campaign") not in ("campaign","survival","sandbox"):
        return jsonify(error="Modo inválido"),400
    try:
        payload=json.dumps(data,ensure_ascii=False,allow_nan=False)
    except (ValueError, TypeError):
        return jsonify(error="Progresso inválido"),400
    with connect() as c:
        c.execute("INSERT INTO saves(player_id,payload) VALUES (?,?) ON CONFLICT(player_id) DO UPDATE SET payload=excluded.payload,updated=CURRENT_TIMESTAMP",(uid,payload))
    return jsonify(ok=True)

if __name__=="__main__":
    app.run(host=os.getenv("HOST","127.0.0.1"),port=int(os.getenv("PORT","5055")))
