from flask import Flask, render_template_string, send_from_directory
from pathlib import Path

app = Flask(__name__)
BASE = Path(__file__).resolve().parent

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.get("/assets/<path:name>")
def assets(name):
    return send_from_directory(BASE / "static", name)

PAGE = r"""
<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#061638">
<title>مهر آوا | دستیار هوشمند شما</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap');
:root{--navy:#04132f;--blue:#087bff;--cyan:#16caff;--glass:rgba(8,28,66,.72);--line:rgba(74,164,255,.55);--white:#edf5ff}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;font-family:'Vazirmatn',Tahoma,sans-serif;color:var(--white);background:#020b20}
body{background:radial-gradient(ellipse at 70% 15%,#123b7d 0,transparent 36%),radial-gradient(ellipse at 20% 85%,#092c62 0,transparent 38%),linear-gradient(135deg,#020a1d,#071b42 55%,#020b20);overflow-x:hidden}
body:before{content:"";position:fixed;inset:0;pointer-events:none;opacity:.38;background-image:radial-gradient(#d5f3ff 1px,transparent 1.5px),radial-gradient(#3daaff 1px,transparent 1.5px);background-size:97px 97px,157px 157px;background-position:12px 20px,55px 80px}
.app{position:relative;display:grid;grid-template-columns:246px minmax(0,1fr);gap:10px;max-width:1600px;min-height:100vh;margin:auto;padding:16px}
.glass{background:linear-gradient(145deg,rgba(8,34,79,.82),rgba(4,17,45,.84));border:1px solid var(--line);box-shadow:0 0 22px rgba(0,145,255,.18),inset 0 0 24px rgba(54,143,255,.07);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px)}
.sidebar{border-radius:34px;padding:24px 16px;display:flex;flex-direction:column;align-items:stretch;min-height:calc(100vh - 32px);overflow:hidden}
.brand{text-align:center;padding:12px 0 22px}
.brand img{width:142px;height:142px;object-fit:cover;border-radius:30px;border:3px solid #16baff;box-shadow:0 0 22px #087bff}
.brand h1{font-size:35px;color:#62c5ff;text-shadow:0 0 16px #078dff;margin:10px 0 0;font-weight:800}
.brand p{margin:3px 0;color:#d9eaff;font-size:14px}
.nav{display:grid;gap:10px;margin-top:12px}
.nav button{font:inherit;text-align:right;color:#e5f1ff;background:transparent;border:1px solid transparent;border-radius:20px;padding:13px 15px;font-size:16px;cursor:pointer}
.nav button.active,.nav button:hover{background:linear-gradient(100deg,#0755c7,#087bff);border-color:#39caff;box-shadow:0 0 18px #087bff55}
.nav span{display:inline-block;width:34px;font-size:20px}
.side-note{margin-top:24px;border:1px solid #2865ae;border-radius:22px;padding:18px;text-align:center;line-height:2;color:#dcecff}
.side-bottom{width:100%;height:220px;object-fit:cover;object-position:center 55%;border-radius:22px;margin-top:auto;opacity:.92}
.main{min-width:0;border-radius:34px;padding:18px;display:flex;flex-direction:column;gap:18px}
.topbar{height:48px;display:flex;align-items:center;justify-content:space-between;padding:0 12px}
.online{display:flex;align-items:center;gap:10px;font-size:17px}
.dot{width:11px;height:11px;border-radius:50%;background:#00e49b;box-shadow:0 0 12px #00e49b}
.avatar{width:48px;height:48px;border-radius:50%;background:linear-gradient(145deg,#8bbcff,#174b9c);display:grid;place-items:center;font-size:25px;border:1px solid #8bc7ff}
.hero{min-height:320px;border-radius:30px;overflow:hidden;position:relative;display:flex;align-items:center;padding:30px;background:linear-gradient(90deg,rgba(2,12,35,.12),rgba(2,12,35,.35)),url('/assets/hero-shrine.png') center/cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(2,11,30,.08),rgba(2,11,30,.62));}
.hero-copy{position:relative;z-index:2;max-width:62%;text-shadow:0 2px 12px #00112f}
.hero-copy h2{font-size:30px;margin:0 0 12px}
.hero-copy p{font-size:22px;line-height:1.9;margin:0}
.hero-heart{color:#25baff;font-size:42px}
.hero-robot{position:absolute;z-index:2;left:12px;bottom:-6px;width:34%;max-width:300px;max-height:300px;object-fit:contain;filter:drop-shadow(0 0 20px #149dff)}
.chat{display:flex;flex-direction:column;gap:14px;padding:8px 4px;min-height:185px}
.bubble{max-width:76%;padding:16px 20px;border-radius:28px;line-height:2;font-size:17px}
.user{align-self:flex-start;background:linear-gradient(135deg,#0753c5,#06347f);border:1px solid #159cff;box-shadow:0 0 18px #087bff22}
.assistant{align-self:flex-end;background:rgba(14,37,79,.82);border:1px solid #4d83c7}
.shortcuts{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.shortcut{min-height:94px;border-radius:22px;padding:14px 8px;text-align:center;font-size:15px;background:linear-gradient(145deg,rgba(11,42,91,.9),rgba(4,19,49,.92));border:1px solid #5685c5;box-shadow:inset 0 0 18px #248aff18}
.shortcut b{display:block;font-size:25px;margin-bottom:4px;color:#45baff}
.composer{display:flex;align-items:center;gap:12px;padding:10px;border-radius:28px;min-height:76px;margin-top:auto}
.composer input{flex:1;min-width:0;background:transparent;border:0;outline:0;color:white;font:inherit;font-size:16px;padding:10px}
.composer input::placeholder{color:#9cb4dc}
.send{width:54px;height:54px;border-radius:50%;border:1px solid #5ed8ff;background:linear-gradient(145deg,#0d9cff,#0644b9);color:white;font-size:24px;cursor:pointer;box-shadow:0 0 18px #078dff77}
.hint{font-size:12px;color:#9eb8dc;text-align:center;margin:0}
.mobile-menu{display:none}
@media(max-width:850px){
 .app{display:block;padding:8px;min-height:100vh}
 .sidebar{display:none;position:fixed;z-index:10;right:8px;top:8px;bottom:8px;width:min(290px,85vw);min-height:0;overflow:auto}
 .sidebar.open{display:flex}
 .main{min-height:calc(100vh - 16px);padding:12px;border-radius:26px;gap:13px}
 .mobile-menu{display:inline-grid;place-items:center;width:42px;height:42px;border-radius:14px;color:white;background:#0b3d82;border:1px solid #4b9de9;font-size:22px}
 .topbar{height:44px}
 .hero{min-height:245px;padding:18px}
 .hero-copy{max-width:70%}
 .hero-copy h2{font-size:22px}
 .hero-copy p{font-size:16px}
 .hero-robot{width:36%;max-height:210px}
 .bubble{max-width:90%;font-size:15px}
 .shortcuts{grid-template-columns:repeat(2,1fr);gap:8px}
 .shortcut{min-height:76px;font-size:13px}
 .composer{min-height:66px}
 .side-bottom{height:160px}
}
</style>
</head>
<body>
<div class="app">
<aside class="sidebar glass" id="sidebar">
 <div class="brand">
  <img src="/assets/shrine.png" alt="حرم امام رضا">
  <h1>مهر آوا</h1><p>دستیار هوشمند شما</p>
 </div>
 <nav class="nav">
  <button class="active"> <span>⌂</span>خانه</button>
  <button><span>▣</span>تاریخچه گفتگوها</button>
  <button><span>⚙</span>تنظیمات</button>
  <button><span>ⓘ</span>درباره ما</button>
  <button><span>★</span>پشتیبانی</button>
 </nav>
 <div class="side-note">با مهر آوا<br>همیشه همراه باشید 💗</div>
 <img class="side-bottom" src="/assets/shrine.png" alt="نمای حرم">
</aside>
<main class="main glass">
 <header class="topbar">
  <button class="mobile-menu" onclick="document.getElementById('sidebar').classList.toggle('open')" aria-label="بازکردن منو">☰</button>
  <div class="online">آنلاین <i class="dot"></i></div>
  <div class="avatar">👤</div>
 </header>
 <section class="hero">
  <div class="hero-copy"><h2>سلام!</h2><p>من مهر آوا هستم <span class="hero-heart">♥</span><br>هر سوالی داری بپرس...</p></div>
  <img class="hero-robot" src="/assets/robot.png" alt="ربات مهر آوا">
 </section>
 <section class="chat" id="chat">
  <div class="bubble user">سلام مهر آوا 🌸<br>امیدوارم حالت خوب باشه!</div>
  <div class="bubble assistant">سلام دوست خوبم 😊<br>من هم خیلی خوشحالم که اینجا هستی.<br>هر سوالی داری، درباره هر موضوعی با خیال راحت بپرس. 💙</div>
 </section>
 <section class="shortcuts">
  <div class="shortcut"><b>☼</b>مشاوره و راهنمایی</div>
  <div class="shortcut"><b>♜</b>اطلاعات مذهبی</div>
  <div class="shortcut"><b>●</b>سوالات عمومی</div>
  <div class="shortcut"><b>▦</b>سایر امکانات</div>
  <div class="shortcut"><b>▧</b>عکس حرم امام رضا</div>
  <div class="shortcut"><b>⚙</b>تنظیمات شخصی</div>
 </section>
 <form class="composer glass" id="form">
  <button class="send" type="submit" aria-label="ارسال">➤</button>
  <input id="message" autocomplete="off" placeholder="پیام خود را بنویسید..." />
  <span style="font-size:24px;color:#8bbcff">☻</span>
 </form>
 <p class="hint" id="status">برای شروع، مدل هوش مصنوعی در مرورگر بارگذاری می‌شود؛ بار اول ممکن است چند دقیقه طول بکشد.</p>
</main>
</div>
<script type="module">
const chat = document.getElementById('chat');
const form = document.getElementById('form');
const input = document.getElementById('message');
const status = document.getElementById('status');
let engine = null;
let loading = null;

async function getEngine(){
 if(engine) return engine;
 if(loading) return loading;
 loading = (async()=>{
   status.textContent = 'در حال آماده‌سازی موتور هوش مصنوعی...';
   const { CreateMLCEngine } = await import('https://esm.run/@mlc-ai/web-llm');
   const model = 'Qwen2.5-1.5B-Instruct-q4f16_1-MLC';
   engine = await CreateMLCEngine(model, {
     initProgressCallback: (p)=>{ status.textContent = 'آماده‌سازی مدل: ' + Math.round((p.progress || 0)*100) + '%'; }
   });
   status.textContent = 'مهر آوا آماده گفتگو است 💙';
   return engine;
 })();
 try { return await loading; } finally { loading = null; }
}
function addBubble(text, cls){
 const el = document.createElement('div');
 el.className = 'bubble ' + cls;
 el.textContent = text;
 chat.appendChild(el);
 el.scrollIntoView({behavior:'smooth',block:'nearest'});
 return el;
}
form.addEventListener('submit', async (e)=>{
 e.preventDefault();
 const prompt = input.value.trim();
 if(!prompt) return;
 input.value = '';
 addBubble(prompt,'user');
 const reply = addBubble('در حال فکر کردن...','assistant');
 const button = form.querySelector('button');
 button.disabled = true;
 try{
   const ai = await getEngine();
   const result = await ai.chat.completions.create({
     messages:[
       {role:'system',content:'تو مهر آوا هستی؛ یک دستیار فارسی‌زبان مهربان، دقیق، صادق و مفید. به فارسی روان پاسخ بده. اگر مطمئن نیستی، صادقانه بگو.'},
       {role:'user',content:prompt}
     ],
     temperature:0.7,
     max_tokens:500
   });
   reply.textContent = result.choices?.[0]?.message?.content || 'پاسخی دریافت نشد.';
 }catch(err){
   reply.textContent = 'مدل روی این دستگاه بارگذاری نشد. برای اجرای هوش مصنوعی بدون کلید، مرورگر باید از WebGPU پشتیبانی کند و حافظه کافی داشته باشد. جزئیات: ' + (err?.message || err);
   status.textContent = 'بارگذاری مدل ناموفق بود.';
 }finally{button.disabled=false;}
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
