import requests
import json
import datetime
import os

# Konfigurasi
LOG_FILE = 'app.log'
ES_URL = 'http://localhost:9200/logs-latihan/_doc' 

def push_logs():
    if not os.path.exists(LOG_FILE):
        print(f"File {LOG_FILE} tidak ditemukan!")
        return

    print("=== MENGIRIM LOG KE ELASTICSEARCH... ===")
    
    with open(LOG_FILE, 'r') as f:
        lines = f.readlines()
        
    count = 0
    for line in lines:
        if not line.strip(): continue
        
        # Buat struktur data JSON untuk Elasticsearch
        payload = {
            "message": line.strip(),
            "@timestamp": datetime.datetime.now().isoformat(),
            "keterangan": "Simulasi Incident Response"
        }
        
        try:
            # Kirim log via HTTP POST
            r = requests.post(ES_URL, json=payload, headers={"Content-Type": "application/json"})
            if r.status_code in [200, 201]:
                count += 1
        except Exception as e:
            print(f"Gagal kirim: {e}")
            
    print(f"=== SUKSES! {count} baris log berhasil dikirim. ===")

if __name__ == "__main__":
    push_logs()
