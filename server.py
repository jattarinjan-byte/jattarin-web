"""
Local Development Server with SQLite Database
สำหรับทดสอบระบบ Portfolio + Database แบบ Local ก่อน Deploy ขึ้น Cloudflare / Google Cloud
"""

import os
import sqlite3
import json
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8080
DB_FILE = os.path.join(os.path.dirname(__file__), "portfolio.db")
SCHEMA_FILE = os.path.join(os.path.dirname(__file__), "schema.sql")

def init_db():
    """สร้างตารางในฐานข้อมูล SQLite อัตโนมัติจาก schema.sql"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    if os.path.exists(SCHEMA_FILE):
        with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
            cursor.executescript(f.read())
    conn.commit()
    conn.close()
    print(f"[OK] Initialized SQLite Database: {DB_FILE}")

class PortfolioHandler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/api/contact":
            content_length = int(self.headers.get("Content-Length", 0))
            post_body = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_body.decode("utf-8"))
                name = data.get("name", "").strip()
                email = data.get("email", "").strip()
                subject = data.get("subject", "").strip()
                message = data.get("message", "").strip()

                if not name or not email or not message:
                    self.send_response(400)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.end_headers()
                    self.wfile.write(json.dumps({"success": False, "error": "Missing fields"}).encode("utf-8"))
                    return

                # บันทึกลง SQLite
                conn = sqlite3.connect(DB_FILE)
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO contacts (name, email, subject, message) VALUES (?, ?, ?, ?)",
                    (name, email, subject, message)
                )
                conn.commit()
                contact_id = cursor.lastrowid
                conn.close()

                self.send_response(201)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                response = {
                    "success": True,
                    "id": contact_id,
                    "message": "บันทึกลงฐานข้อมูล SQLite สำเร็จแล้ว!"
                }
                self.wfile.write(json.dumps(response, ensure_ascii=False).encode("utf-8"))
                print(f"[MSG] New message saved from: {name} ({email})")

            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"success": False, "error": str(e)}).encode("utf-8"))
        else:
            super().do_POST()

    def do_GET(self):
        if self.path == "/api/contact":
            # ดูรายการข้อความที่ถูกส่งเข้ามา
            conn = sqlite3.connect(DB_FILE)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC")
            rows = [dict(row) for row in cursor.fetchall()]
            conn.close()

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"success": True, "data": rows}, ensure_ascii=False).encode("utf-8"))
        else:
            super().do_GET()

if __name__ == "__main__":
    init_db()
    os.chdir(os.path.dirname(__file__))
    server = HTTPServer(("0.0.0.0", PORT), PortfolioHandler)
    print(f"[START] Server running at: http://localhost:{PORT}")
    print(f"[INFO] Web Domain simulation: http://localhost:{PORT}")
    print(f"[API] Check Contact Messages API: http://localhost:{PORT}/api/contact")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        server.server_close()
