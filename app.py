import logging
from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# --- 1. PREPARATION: LOGGING ---
# Mengaktifkan pencatatan log agar semua aktivitas terekam
logging.basicConfig(filename='app.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# --- 2. RECOVERY: BUKA BLOKIR ---
# List dikosongkan kembali agar user valid bisa akses
# (Sebelumnya berisi IP '127.0.0.1' saat tahap Containment)
BLOCKED_IPS = [] 

# --- 3. ERADICATION: PASSWORD KUAT ---
# Credential admin telah diperbarui untuk menutup celah keamanan
VALID_USERNAME = "admin"
VALID_PASSWORD = "NewStrongPassword#2025!"

@app.before_request
def limit_remote_addr():
    """
    Fungsi keamanan untuk memblokir IP yang ada di blacklist.
    """
    client_ip = request.remote_addr
    if client_ip in BLOCKED_IPS:
        app.logger.warning(f"BLOCKED access attempt from banned IP: {client_ip}")
        return abort(403)  # Akses Ditolak (Forbidden)

@app.route('/')
def home():
    return "Aplikasi Simulasi DevSecOps - Sistem Telah Pulih & Aman"

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # Verifikasi Login dengan Password Baru
    if username == VALID_USERNAME and password == VALID_PASSWORD:
        app.logger.info(f"Successful login for user: {username}")
        return jsonify({"message": "Login Berhasil", "status": "success"}), 200
    else:
        # Mencatat log jika ada percobaan login gagal
        app.logger.warning("Failed login attempt from IP %s", request.remote_addr)
        return jsonify({"message": "Login Gagal", "status": "failed"}), 401

if __name__ == '__main__':
    print("✅ SYSTEM RECOVERED: Layanan berjalan normal dengan keamanan yang ditingkatkan.")
    app.run(host='0.0.0.0', port=5000)
