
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
*{box-sizing:border-box}
body{margin:0;background:#0b1020;color:#edf2ff;font-family:Tahoma,Arial,sans-serif}
header{height:65px;background:#111a30;border-bottom:1px solid #263452;
display:flex;align-items:center;padding:0 18px;gap:12px}
.logo{width:39px;height:39px;border-radius:13px;background:#2878ef;
display:grid;place-items:center;font-size:23px}
header strong{font-size:19px}
header small{display:block;color:#9eacc9;font-size:11px;margin-top:4px}
main{max-width:850px;margin:auto;height:calc(100dvh - 65px);
display:flex;flex-direction:column;padding:15px}
#messages{flex:1;overflow-y:auto;padding:8px 2px}
.welcome{text-align:center;margin:15vh auto 20px}
.welcome h1{font-size:30px;color:#75aaff}
.welcome p{color:#aab8d4;line-height:2}
.msg{max-width:88%;padding:13px 15px;border-radius:17px;
margin:12px 0;line-height:2;white-space:pre-wrap;overflow-wrap:anywhere}
.user{background:#1c4f9d;margin-right:auto;border-bottom-left-radius:5px}
.ai{background:#18233a;margin-left:auto;border-bottom-right-radius:5px}
#status{color:#aab8d4;font-size:12px;padding:5px}
form{display:flex;gap:9px;background:#141e34;padding:10px;
border:1px solid #2a3b5d;border-radius:17px}
textarea{flex:1;resize:none;background:transparent;color:white;
border:0;outline:0;font:15px Tahoma;min-height:45px;max-height:130px;padding:12px}
button{border:0;border-radius:12px;background:#2878ef;color:white;
padding:0 19px;font:14px Tahoma;cursor:pointer}
button:disabled{opacity:.5}
footer{text-align:center;color:#71809e;font-size:10px;padding:10px}
</style>
</head>
<body>
<header>
 <div class="logo">✦</div>
 <div><strong>مهر آوا</strong><small>دستیار هوشمند فارسی‌زبان</small></div>
</header>
<main>
 <div id="messages">
  <div class="welcome" id="welcome">
   <h1>سلام! من مهر آوا هستم 🌙</h1>
   <p>چه کاری می‌تونم برات انجام بدم؟<br>هر سؤالی داری بپرس.</p>
  </div>
 </div>
 <div id="status">آماده گفت‌وگو</div>
 <form id="form">
  <textarea id="input" placeholder="پیامت رو اینجا بنویس..." rows="1"></textarea>
  <button id="send">ارسال</button>
 </form>
 <footer>مهر آوا · نسخه آزمایشی</footer>
</main>
<script>
const messages = document.getElementById("messages");
const input = document.getElementById("input");
const send = document.getElementById("send");
const statusText = document.getElementById("status");
let history = [];

function addMessage(text, who) {
 document.getElementById("welcome")?.remove();
 const div = document.createElement("div");
 div.className = "msg " + who;
 div.textContent = text;
 messages.appendChild(div);
 messages.scrollTop = messages.scrollHeight;
}

document.getElementById("form").addEventListener("submit", async (e) => {
 e.preventDefault();
 const text = input.value.trim();
 if (!text || send.disabled) return;

 addMessage(text, "user");
 history.push({role:"user", content:text});
 input.value = "";
 send.disabled = true;
 statusText.textContent = "مهر آوا در حال فکر کردنه...";

 try {
  const response = await fetch("/api/chat", {
   method:"POST",
   headers:{"Content-Type":"application/json"},
   body:JSON.stringify({messages:history})
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || "خطا در دریافت پاسخ");
  addMessage(data.reply, "ai");
  history.push({role:"assistant", content:data.reply});
  statusText.textContent = "آماده گفت‌وگو";
 } catch(err) {
  addMessage("خطا: " + err.message, "ai");
  history.pop();
  statusText.textContent = "ارتباط برقرار نشد";
 } finally {
  send.disabled = false;
  input.focus();
 }
});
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
    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        return jsonify({"error": "کلید API هنوز در تنظیمات سرور ثبت نشده است."}), 503

    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])

    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "پیام معتبری دریافت نشد."}), 400

    safe_messages = []
    for item in messages[-20:]:
        if not isinstance(item, dict):
            continue
        role = item.get("role")
        content = item.get("content")
        if role in ("user", "assistant") and isinstance(content, str):
            safe_messages.append({
                "role": role,
                "content": content[:5000]
            })

    if not safe_messages or safe_messages[-1]["role"] != "user":
        return jsonify({"error": "پیام کاربر معتبر نیست."}), 400

    payload = {
        "model": MODEL,
        "instructions": "تو مهر آوا هستی؛ یک دستیار هوشمند، مودب، دقیق و فارسی‌زبان. پاسخ‌ها را روشن و دوستانه بده.",
        "input": safe_messages,
        "store": False
    }

    try:
        response = requests.post(
            "https://api.openai.com/v1/responses",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=90
        )

        result = response.json()

        if response.status_code != 200:
            error = result.get("error", {}).get("message", "خطای سرویس هوش مصنوعی")
            return jsonify({"error": error}), 502

        answer = result.get("output_text", "")

        if not answer:
            for output in result.get("output", []):
                for part in output.get("content", []):
                    if part.get("type") == "output_text":
                        answer += part.get("text", "")

        if not answer:
            answer = "پاسخی دریافت نشد. دوباره امتحان کن."

        return jsonify({"reply": answer})

    except requests.Timeout:
        return jsonify({"error": "پاسخ‌گویی بیش از حد طول کشید. دوباره تلاش کن."}), 504
    except requests.RequestException:
        return jsonify({"error": "ارتباط با سرویس هوش مصنوعی برقرار نشد."}), 502
    except Exception:
        return jsonify({"error": "یک خطای غیرمنتظره رخ داد."}), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
