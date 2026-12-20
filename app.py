
import os
import requests
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

PAGE = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>مهر آوا | دستیار هوشمند</title>
<style>
:root{
 --bg:#080e1d;--panel:#101a30;--panel2:#172440;
 --text:#edf3ff;--muted:#91a2c2;--blue:#347ff5;
 --border:#263655;
}
body.light{
 --bg:#edf2fa;--panel:#fff;--panel2:#e5ecf8;
 --text:#17233b;--muted:#64748b;--blue:#2563eb;--border:#d4deed;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);
 font-family:Tahoma,Arial,sans-serif;transition:.2s}
button,input,textarea{font-family:inherit}
button{cursor:pointer}
.app{display:flex;height:100dvh;overflow:hidden}
.sidebar{width:255px;background:var(--panel);border-left:1px solid var(--border);
 padding:17px;display:flex;flex-direction:column;gap:14px}
.brand{display:flex;align-items:center;gap:10px;padding:8px}
.logo{width:43px;height:43px;border-radius:14px;background:linear-gradient(135deg,#2378f5,#8a54e8);
 display:grid;place-items:center;font-size:23px}
.brand b{font-size:19px}
.brand small{display:block;color:var(--muted);font-size:10px;margin-top:5px}
.new,.sidebtn{width:100%;padding:12px;border:1px solid var(--border);
 background:var(--panel2);color:var(--text);border-radius:12px;text-align:right}
.new{background:var(--blue);color:white;border:0;text-align:center}
.sidebtn:hover,.new:hover{filter:brightness(1.12)}
.section{color:var(--muted);font-size:11px;padding:8px}
.history{overflow:auto;flex:1}
.history button{display:block;width:100%;border:0;background:none;color:var(--muted);
 padding:11px;text-align:right;border-radius:9px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.history button:hover{background:var(--panel2);color:var(--text)}
.profile{border-top:1px solid var(--border);padding-top:13px;
 display:flex;align-items:center;gap:10px}
.avatar{width:37px;height:37px;border-radius:50%;background:#294b81;
 display:grid;place-items:center}
.profile small{color:var(--muted);font-size:10px}
.main{flex:1;min-width:0;display:flex;flex-direction:column}
.top{height:65px;border-bottom:1px solid var(--border);display:flex;
 align-items:center;justify-content:space-between;padding:0 20px}
.topright{display:flex;align-items:center;gap:10px}
.top button,.iconbtn{background:var(--panel2);color:var(--text);
 border:1px solid var(--border);border-radius:10px;padding:9px 12px}
.online{font-size:11px;color:#42cf9b}
.content{flex:1;overflow:auto;padding:17px}
.hero{max-width:950px;margin:0 auto 20px;border-radius:19px;overflow:hidden;
 position:relative;height:155px;background:#172b51}
.hero img{width:100%;height:100%;object-fit:cover;opacity:.73}
.heroText{position:absolute;inset:0;display:flex;flex-direction:column;
 justify-content:center;padding:22px;background:linear-gradient(90deg,transparent,#081326dd)}
.heroText b{font-size:21px}
.heroText span{font-size:12px;margin-top:9px;color:#d4e5ff}
.welcome{text-align:center;margin:35px auto 28px}
.welcome h1{font-size:27px;color:var(--blue)}
.welcome p{color:var(--muted);line-height:2;font-size:13px}
.features{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin:20px auto}
.feature{background:var(--panel);border:1px solid var(--border);
 border-radius:12px;padding:12px 15px;color:var(--muted);font-size:11px}
.chat{max-width:850px;margin:auto}
.msg{max-width:88%;padding:13px 15px;border-radius:15px;
 margin:12px 0;line-height:2;white-space:pre-wrap;overflow-wrap:anywhere}
.user{background:#2057a5;color:white;margin-right:auto}
.ai{background:var(--panel2);margin-left:auto}
.composer{max-width:850px;margin:0 auto;width:100%;padding:12px 15px 5px}
form{display:flex;gap:9px;background:var(--panel);padding:10px;
 border:1px solid var(--border);border-radius:16px}
textarea{flex:1;resize:none;background:transparent;color:var(--text);
 border:0;outline:0;font-size:14px;min-height:43px;padding:11px}
.send{background:var(--blue);color:white;border:0;border-radius:11px;padding:0 18px}
.status{text-align:center;color:var(--muted);font-size:10px;padding:9px}
.page{display:none;max-width:750px;margin:25px auto;background:var(--panel);
 border:1px solid var(--border);border-radius:17px;padding:22px}
.page h2{margin-top:0}
.field{display:flex;flex-direction:column;gap:9px;margin:20px 0}
.field label{font-size:13px}
.field input,.field select{padding:13px;border:1px solid var(--border);
 border-radius:10px;background:var(--panel2);color:var(--text);width:100%}
.action{background:var(--blue);color:white;border:0;padding:12px 17px;border-radius:10px}
.danger{background:#a83248;color:white;border:0;padding:10px;border-radius:10px}
#file{display:none}
footer{text-align:center;color:var(--muted);font-size:10px;padding:9px}
@media(max-width:650px){
 .sidebar{width:68px;padding:9px 6px;align-items:center}
 .brand{padding:5px}.brand div:last-child,.new span,.section,.history,.profile div:last-child{display:none}
 .new{font-size:19px;width:48px;height:45px;padding:5px}
 .sidebtn{width:48px;text-align:center;padding:12px 3px;font-size:16px}
 .profile{justify-content:center}
 .top{padding:0 10px}.topright{gap:5px}
 .top button{padding:8px;font-size:11px}
 .content{padding:10px}.hero{height:125px}
 .welcome{margin:28px auto}.welcome h1{font-size:22px}
}
</style>
</head>
<body>
<div class="app">
<aside class="sidebar">
 <div class="brand"><div class="logo">✦</div><div><b>مهر آوا</b><small>دستیار هوشمند</small></div></div>
 <button class="new" onclick="newChat()">＋ <span>گفت‌وگوی جدید</span></button>
 <button class="sidebtn" onclick="showPage('home')">⌂ خانه</button>
 <button class="sidebtn" onclick="showPage('settings')">⚙ تنظیمات</button>
 <div class="section">گفتگوهای اخیر</div>
 <div class="history" id="history"></div>
 <div class="profile"><div class="avatar">🌙</div><div><b>مهر آوا</b><br><small>نسخه آزمایشی</small></div></div>
</aside>
<section class="main">
 <header class="top">
  <div class="topright"><b id="pageTitle">گفت‌وگوی جدید</b><span class="online">● آنلاین</span></div>
  <div class="topright">
   <button onclick="toggleTheme()">◐ نمایش</button>
   <button onclick="showPage('settings')">⚙ تنظیمات</button>
  </div>
 </header>
 <div class="content" id="home">
  <div class="hero" id="hero">
   <img id="shrine" alt="نمای حرم" src="https://images.unsplash.com/photo-1564769625905-50e93615e769?w=1200">
   <div class="heroText"><b>به مهر آوا خوش آمدی 🌙</b><span>همیشه آماده گفت‌وگو و کمک به تو هستم</span></div>
  </div>
  <div class="welcome" id="welcome">
   <h1>سلام! من مهر آوا هستم ✨</h1>
   <p>امروز دوست داری درباره چی صحبت کنیم؟<br>هر سؤالی داری بپرس.</p>
   <div class="features">
    <div class="feature">💡 پرسش و پاسخ</div>
    <div class="feature">✍️ نوشتن و خلاقیت</div>
    <div class="feature">📚 یادگیری</div>
   </div>
  </div>
  <div class="chat" id="messages"></div>
 </div>
 <div class="page" id="settings">
  <h2>⚙ تنظیمات مهر آوا</h2>
  <div class="field"><label>مدل هوش مصنوعی</label>
   <select id="model"><option value="gpt-4.1-mini">GPT-4.1 mini</option><option value="gpt-4.1">GPT-4.1</option></select>
  </div>
  <div class="field"><label>تصویر حرم</label>
   <input type="file" id="file" accept="image/*" onchange="changeImage(event)">
   <button class="action" onclick="document.getElementById('file').click()">انتخاب تصویر از گوشی</button>
   <button class="danger" onclick="removeImage()">حذف تصویر حرم</button>
  </div>
  <div class="field"><label>ظاهر برنامه</label>
   <button class="action" onclick="toggleTheme()">تغییر حالت تاریک و روشن</button>
  </div>
  <button class="action" onclick="saveSettings()">ذخیره تنظیمات</button>
  <p id="saved" style="color:#36c99a;font-size:12px"></p>
 </div>
 <div class="composer" id="composer">
  <form id="form">
   <textarea id="input" placeholder="پیامت رو اینجا بنویس..." rows="1"></textarea>
   <button class="send" id="send">ارسال</button>
  </form>
  <div class="status" id="status">مهر آوا آماده گفت‌وگوست</div>
  <footer>ساخته شده با عشق ❤️ توسط مهر آوا</footer>
 </div>
</section>
</div>
<script>
let history=[],chats=[],current=0;
const $=id=>document.getElementById(id);
function showPage(name){
 $("home").style.display=name==="home"?"block":"none";
 $("settings").style.display=name==="settings"?"block":"none";
 $("composer").style.display=name==="home"?"block":"none";
 $("pageTitle").textContent=name==="home"?"گفت‌وگوی مهر آوا":"تنظیمات";
}
function toggleTheme(){document.body.classList.toggle("light")}
function changeImage(e){
 const file=e.target.files[0];if(!file)return;
 if(file.size>3*1024*1024){alert("حجم تصویر باید کمتر از ۳ مگابایت باشد.");return}
 const reader=new FileReader();
 reader.onload=()=>{$("shrine").src=reader.result;$("hero").style.display="block";};
 reader.readAsDataURL(file);
}
function removeImage(){$("hero").style.display="none"}
function saveSettings(){
 localStorage.setItem("mehrModel",$("model").value);
 $("saved").textContent="تنظیمات ذخیره شد ✓";
}
function newChat(){
 history=[];$("messages").innerHTML="";$("welcome").style.display="block";
 $("input").value="";showPage("home");$("pageTitle").textContent="گفت‌وگوی جدید";
}
function addMessage(text,who){
 $("welcome").style.display="none";
 const div=document.createElement("div");div.className="msg "+who;
 div.textContent=text;$("messages").appendChild(div);
 $("messages").scrollIntoView({block:"end",behavior:"smooth"});
}
function renderHistory(){
 $("history").innerHTML="";
 chats.forEach((chat,i)=>{
  const b=document.createElement("button");b.textContent="💬 "+chat.title;
  b.onclick=()=>{current=i;history=chat.messages.slice();$("messages").innerHTML="";
   $("welcome").style.display="none";history.forEach(m=>addMessage(m.content,m.role==="user"?"user":"ai"));showPage("home")};
  $("history").appendChild(b);
 });
}
$("form").addEventListener("submit",async e=>{
 e.preventDefault();const text=$("input").value.trim();
 if(!text||$("send").disabled)return;
 addMessage(text,"user");history.push({role:"user",content:text});
 $("input").value="";$("send").disabled=true;$("status").textContent="مهر آوا در حال فکر کردنه...";
 try{
  const r=await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({messages:history,model:$("model").value})});
  const data=await r.json();if(!r.ok)throw Error(data.error||"خطا");
  addMessage(data.reply,"ai");history.push({role:"assistant",content:data.reply});
  if(!chats[current])chats[current]={title:text.slice(0,30),messages:[]};
  chats[current].messages=history.slice();renderHistory();
  $("status").textContent="آماده گفت‌وگو";
 }catch(err){addMessage("خطا: "+err.message,"ai");history.pop();$("status").textContent="ارتباط برقرار نشد"}
 finally{$("send").disabled=false}
});
$("model").value=localStorage.getItem("mehrModel")||"gpt-4.1-mini";
</script>
</body>
</html>
"""

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.get("/api/health")
def health():
    return jsonify({"ok": True, "app": "Mehr Ava"})

@app.post("/api/chat")
def chat():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        return jsonify({"error": "اتصال هوش مصنوعی هنوز در سرور تنظیم نشده است."}), 503

    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])
    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "پیام معتبر نیست."}), 400

    safe = []
    for m in messages[-20:]:
        if isinstance(m, dict) and m.get("role") in ("user", "assistant") and isinstance(m.get("content"), str):
            safe.append({"role": m["role"], "content": m["content"][:4000]})
    if not safe or safe[-1]["role"] != "user":
        return jsonify({"error": "پیام کاربر معتبر نیست."}), 400

    model = data.get("model", MODEL)
    if model not in ("gpt-4.1-mini", "gpt-4.1"):
        model = MODEL

    try:
        r = requests.post(
            "https://api.openai.com/v1/responses",
            headers={"Authorization": "Bearer " + key},
            json={
                "model": model,
                "instructions": "تو مهر آوا هستی؛ دستیار فارسی‌زبان دقیق، مودب و دوستانه.",
                "input": safe,
                "store": False
            },
            timeout=90
        )
        result = r.json()
        if r.status_code != 200:
            return jsonify({"error": result.get("error", {}).get("message", "خطای سرویس هوش مصنوعی")}), 502

        answer = result.get("output_text", "")
        if not answer:
            for item in result.get("output", []):
                for part in item.get("content", []):
                    if part.get("type") == "output_text":
                        answer += part.get("text", "")
        return jsonify({"reply": answer or "پاسخی دریافت نشد."})
    except requests.RequestException:
        return jsonify({"error": "ارتباط با سرویس برقرار نشد."}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
