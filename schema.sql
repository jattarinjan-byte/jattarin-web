CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    subject TEXT,
    message TEXT NOT NULL,
    status TEXT DEFAULT 'unread',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS visitors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT DEFAULT '/',
    ip_address TEXT,
    user_agent TEXT,
    visited_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO contacts (name, email, subject, message)
VALUES ('HR Tech Recruit Team', 'hr@techcorp.com', 'นัดสัมภาษณ์งานตำแหน่ง Junior Full-Stack Developer', 'สวัสดีครับ สนใจพอร์ตโฟลิโอของคุณ ต้องการนัดสัมภาษณ์เบื้องต้นครับ');
