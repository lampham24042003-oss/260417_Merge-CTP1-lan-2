import base64

with open('260417_CTP1 ASO + GG + ASA/CTP_ASO_Dashboard_2026.html', 'rb') as f1:
    b64_1 = base64.b64encode(f1.read()).decode('utf-8')

with open('insight content ctp1/dashboard.html', 'rb') as f2:
    b64_2 = base64.b64encode(f2.read()).decode('utf-8')

html_template = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cờ Tỷ Phú - Master Dashboard</title>
<style>
  :root {{
    --bg-color: #0d0d14;
    --tab-bg: #13131f;  
    --tab-hover: #1e1e2d;
    --text-muted: #8888aa;
    --text-active: #f5c518;
    --border-color: rgba(255,255,255,0.08);
  }}
  body, html {{ 
    margin: 0; padding: 0; height: 100vh; overflow: hidden; 
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; 
    background: var(--bg-color); 
    color: white; 
  }}
  .tabs {{ 
    display: flex; 
    background: var(--tab-bg); 
    padding: 10px 24px 0; 
    border-bottom: 1px solid var(--border-color); 
    gap: 8px;
  }}
  .tab {{ 
    padding: 12px 28px; 
    cursor: pointer; 
    border-radius: 12px 12px 0 0; 
    background: transparent; 
    color: var(--text-muted); 
    font-weight: 600; 
    font-size: 14px; 
    transition: all 0.2s ease; 
    border: 1px solid transparent; 
    border-bottom: none;
    outline: none; 
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .tab:hover {{ 
    color: white; 
    background: var(--tab-hover); 
  }}
  .tab.active {{ 
    background: var(--bg-color); 
    color: var(--text-active); 
    border-color: var(--border-color);
  }}
  .tab.active::after {{
    content: '';
    position: absolute;
    bottom: -1px;
    left: 0;
    right: 0;
    height: 1px;
    background: var(--bg-color);
  }}
  .tab-wrap {{ position: relative; }}
  
  .iframes {{ 
    height: calc(100vh - 46px); 
    width: 100%; 
    position: relative; 
  }}
  iframe {{ 
    width: 100%; 
    height: 100%; 
    border: none; 
    position: absolute; 
    top: 0; left: 0; 
    opacity: 0; 
    pointer-events: none; 
    transition: opacity 0.3s; 
  }}
  iframe.active {{ 
    opacity: 1; 
    pointer-events: all; 
    z-index: 10; 
  }}
</style>
</head>
<body>
<div class="tabs">
  <div class="tab-wrap">
    <button class="tab active" onclick="switchTab(1)">
      <span style="font-size:16px">📈</span> ASO Strategy Dashboard 2026
    </button>
  </div>
  <div class="tab-wrap">
    <button class="tab" onclick="switchTab(2)">
      <span style="font-size:16px">🎨</span> Content Strategy Dashboard 
    </button>
  </div>
</div>
<div class="iframes">
  <iframe id="frame1" class="active" src="data:text/html;charset=utf-8;base64,{b64_1}"></iframe>
  <iframe id="frame2" src="data:text/html;charset=utf-8;base64,{b64_2}"></iframe>
</div>
<script>
  function switchTab(tabIndex) {{
    document.querySelectorAll('.tab').forEach((t, i) => {{
      t.classList.toggle('active', i + 1 === tabIndex);
    }});
    document.querySelectorAll('iframe').forEach((f, i) => {{
      f.classList.toggle('active', i + 1 === tabIndex);
    }});
  }}
</script>
</body>
</html>"""

with open('CTP_Master_Dashboard_Combined.html', 'w', encoding='utf-8') as out:
    out.write(html_template)
print("Done creating CTP_Master_Dashboard_Combined.html!")
