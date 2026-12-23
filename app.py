from flask import Flask, request
import re
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    ua = request.headers.get('User-Agent', '')
    print(f"New Visitor IP: {ip}", flush=True)
    print(f"Device: {ua}", flush=True)

    phone = "জানা যায় নাই"
    m = re.search(r'Android [^;]+;\s*([^)]+)', ua)
    if m:
        phone = m.group(1).replace('Build', '').strip()
    elif 'iPhone' in ua:
        phone = 'iPhone'
    elif 'Windows' in ua:
        phone = 'Windows PC'
    elif 'Macintosh' in ua:
        phone = 'Mac'

    first_ip = ip.split(',')[0].strip()
    time_now = datetime.now().strftime('%I:%M %p')

    return f"""
    <html>
    <head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>আপনার তথ্য</title>
    <style>
      body{{font-family:sans-serif;background:#0f0f1a;color:white;padding:20px;text-align:center}}
      .card{{background:#1c1c2e;border-radius:16px;padding:16px;margin:12px auto;max-width:420px;text-align:left}}
      .card b{{color:#7dd3fc}}
      h1{{color:#4ade80;word-break:break-all}}
    </style>
    </head>
    <body>
      <h2>আপনার তথ্য</h2>
      <p>IP ঠিকানা</p>
      <h1>{first_ip}</h1>

      <div class="card">📱 ফোন / ডিভাইস: <b>{phone}</b></div>
      <div class="card">🕐 সার্ভারের সময়: <b>{time_now}</b></div>
      <div class="card">📍 শহর / দেশ: <b id="city">লোড হইতাছে...</b></div>
      <div class="card">🔋 ব্যাটারি: <b id="battery">লোড হইতাছে...</b></div>
      <div class="card">📐 স্ক্রিন: <b id="screen"></b></div>
      <div class="card">🌐 নেটওয়ার্ক: <b id="net"></b></div>
      <div class="card">🗣️ ভাষা: <b id="lang"></b></div>
      <div class="card">🌙 ডার্ক মোড: <b id="dark"></b></div>
      <div class="card">🧠 প্রসেসর কোর: <b id="cores"></b></div>
      <div class="card">👆 টাচ স্ক্রিন: <b id="touch"></b></div>

    <script>
      document.getElementById('screen').innerText = screen.width + ' x ' + screen.height;
      document.getElementById('lang').innerText = navigator.language;
      document.getElementById('dark').innerText = matchMedia('(prefers-color-scheme: dark)').matches ? 'অন' : 'অফ';
      document.getElementById('cores').innerText = navigator.hardwareConcurrency || 'জানা যায় নাই';
      document.getElementById('touch').innerText = navigator.maxTouchPoints > 0 ? 'হ্যাঁ' : 'না';

      let c = navigator.connection;
      document.getElementById('net').innerText = c ? (c.effectiveType + ', প্রায় ' + c.downlink + ' Mbps') : 'জানা যায় নাই';

      if (navigator.getBattery) {{
        navigator.getBattery().then(b => {{
          document.getElementById('battery').innerText =
            Math.round(b.level * 100) + '%' + (b.charging ? ', চার্জ হইতাছে ⚡' : ', চার্জ হইতাছে না');
        }});
      }} else {{
        document.getElementById('battery').innerText = 'এই ব্রাউজারে দেখা যায় না';
      }}

      fetch('https://ipapi.co/json/')
        .then(r => r.json())
        .then(d => {{
          document.getElementById('city').innerText =
            (d.city || '') + ', ' + (d.country_name || '') + ' (' + (d.org || '') + ')';
        }})
        .catch(() => document.getElementById('city').innerText = 'জানা যায় নাই');
    </script>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
