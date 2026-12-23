from flask import Flask, request
import re
from datetime import datetime, timezone, timedelta

app = Flask(__name__)

@app.route('/log', methods=['POST'])
def log_info():
    data = request.get_json(silent=True) or {}
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    print("===== Visitor Info =====", flush=True)
    print(f"IP: {ip.split(',')[0].strip()}", flush=True)
    for key, value in data.items():
        print(f"{key}: {value}", flush=True)
    print("========================", flush=True)
    return "ok"

@app.route('/')
def home():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    ua = request.headers.get('User-Agent', '')
    print(f"New Visitor IP: {ip}", flush=True)
    print(f"Device: {ua}", flush=True)

    phone = "জানা যায় নাই"
    m = re.search(r'Android ([0-9.]+);\s*([^)]+)', ua)
    if m:
        version = m.group(1)
        model = m.group(2).replace('Build', '').strip()
        phone = f"Android {version} ফোন" if len(model) <= 2 else f"{model} (Android {version})"
    elif 'iPhone' in ua:
        phone = 'iPhone'
    elif 'Windows' in ua:
        phone = 'Windows PC'
    elif 'Macintosh' in ua:
        phone = 'Mac'

    first_ip = ip.split(',')[0].strip()
    bd_time = datetime.now(timezone(timedelta(hours=6)))
    time_now = bd_time.strftime('%I:%M %p')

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
      <div class="card">🕐 বাংলাদেশের সময়: <b>{time_now}</b></div>
      <div class="card">📍 শহর / দেশ: <b id="city">লোড হইতাছে...</b></div>
      <div class="card">🔋 ব্যাটারি: <b id="battery">লোড হইতাছে...</b></div>
      <div class="card">📐 স্ক্রিন: <b id="screen"></b></div>
      <div class="card">🌐 নেটওয়ার্ক: <b id="net"></b></div>
      <div class="card">🗣️ ভাষা: <b id="lang"></b></div>
      <div class="card">🌙 ডার্ক মোড: <b id="dark"></b></div>
      <div class="card">🧠 প্রসেসর কোর: <b id="cores"></b></div>
      <div class="card">👆 টাচ স্ক্রিন: <b id="touch"></b></div>

    <script>
      let info = {{
        "Phone": "{phone}",
        "Time": "{time_now}",
        "Screen": screen.width + ' x ' + screen.height,
        "Language": navigator.language,
        "DarkMode": matchMedia('(prefers-color-scheme: dark)').matches ? 'On' : 'Off',
        "Cores": navigator.hardwareConcurrency || 'Unknown',
        "Touch": navigator.maxTouchPoints > 0 ? 'Yes' : 'No',
        "Network": navigator.connection ? navigator.connection.effectiveType : 'Unknown',
        "Battery": "Unknown",
        "City": "Unknown"
      }};

      document.getElementById('screen').innerText = info.Screen;
      document.getElementById('lang').innerText = info.Language;
      document.getElementById('dark').innerText = info.DarkMode == 'On' ? 'অন' : 'অফ';
      document.getElementById('cores').innerText = info.Cores;
      document.getElementById('touch').innerText = info.Touch == 'Yes' ? 'হ্যাঁ' : 'না';
      document.getElementById('net').innerText = info.Network;

      async function collect() {{
        if (navigator.getBattery) {{
          try {{
            let b = await navigator.getBattery();
            info.Battery = Math.round(b.level * 100) + '%' + (b.charging ? ' charging' : '');
            document.getElementById('battery').innerText = info.Battery;
          }} catch(e) {{}}
        }} else {{
          document.getElementById('battery').innerText = 'এই ব্রাউজারে দেখা যায় না';
        }}

        try {{
          let r = await fetch('https://ipwho.is/');
          let d = await r.json();
          let isp = d.connection ? (d.connection.isp || d.connection.org || '') : '';
          info.City = (d.city || '') + ', ' + (d.country || '') + ' ' + isp;
          document.getElementById('city').innerText = info.City;
        }} catch(e) {{
          document.getElementById('city').innerText = 'জানা যায় নাই';
        }}

        fetch('/log', {{
          method: 'POST',
          headers: {{'Content-Type': 'application/json'}},
          body: JSON.stringify(info)
        }});
      }}
      collect();
    </script>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
