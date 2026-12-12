export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // API สำหรับจัดการฟอร์มติดต่อ (เชื่อมต่อ Cloudflare D1 Database)
    if (url.pathname === '/api/contact') {
      if (request.method === 'POST') {
        try {
          const data = await request.json();
          const { name, email, subject, message } = data;

          if (!name || !email || !message) {
            return new Response(JSON.stringify({
              success: false,
              error: 'กรุณากรอกข้อมูล Name, Email และ Message ให้ครบถ้วน'
            }), {
              status: 400,
              headers: { 'Content-Type': 'application/json; charset=utf-8' }
            });
          }

          if (env && env.DB) {
            await env.DB.prepare(
              'INSERT INTO contacts (name, email, subject, message) VALUES (?, ?, ?, ?)'
            ).bind(name, email, subject || '', message).run();

            return new Response(JSON.stringify({
              success: true,
              message: 'บันทึกข้อมูลลง Cloudflare D1 Database เรียบร้อยแล้ว'
            }), {
              status: 201,
              headers: { 'Content-Type': 'application/json; charset=utf-8' }
            });
          }

          return new Response(JSON.stringify({
            success: true,
            simulated: true,
            message: 'ได้รับข้อความเรียบร้อย (กรุณาผูก D1 Binding ชื่อ DB เพื่อบันทึกลงฐานข้อมูลจริง)'
          }), {
            status: 200,
            headers: { 'Content-Type': 'application/json; charset=utf-8' }
          });
        } catch (error) {
          return new Response(JSON.stringify({
            success: false,
            error: error.message || 'เกิดข้อผิดพลาดในการประมวลผล'
          }), {
            status: 500,
            headers: { 'Content-Type': 'application/json; charset=utf-8' }
          });
        }
      }

      if (request.method === 'GET') {
        try {
          if (env && env.DB) {
            const { results } = await env.DB.prepare(
              'SELECT * FROM contacts ORDER BY created_at DESC LIMIT 50'
            ).all();

            return new Response(JSON.stringify({ success: true, data: results }), {
              status: 200,
              headers: { 'Content-Type': 'application/json; charset=utf-8' }
            });
          }

          return new Response(JSON.stringify({
            success: true,
            data: [],
            message: 'Cloudflare D1 ยังไม่ได้เชื่อมต่อ binding DB'
          }), {
            status: 200,
            headers: { 'Content-Type': 'application/json; charset=utf-8' }
          });
        } catch (error) {
          return new Response(JSON.stringify({ success: false, error: error.message }), {
            status: 500,
            headers: { 'Content-Type': 'application/json; charset=utf-8' }
          });
        }
      }
    }

    // ส่งไฟล์หน้าเว็บและรูปภาพ (index.html, profile.jpg)
    return env.ASSETS.fetch(request);
  }
};
