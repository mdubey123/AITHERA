import os
import gradio as gr
import google.generativeai as genai
from dotenv import load_dotenv

# ✅ Load environment variables
load_dotenv()
api_key = os.getenv("Your API")  # Ensure your .env file contains: GEMINI_API_KEY=your_key_here

# ✅ Validate API key
if not api_key:
    raise ValueError("not found")

# ✅ Configure Gemini
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

# ✅ Session memory
chat_history = []

# ✅ Therapy chat logic
def therapy_chat(user_input, show_history):
    chat_history.append(("user", user_input))

    prompt = f"""
You are a compassionate AI therapist named MindHeal.

Step 1: Detect the emotion in the user's message (like anxiety, sadness, overwhelm, loneliness, etc.).
Step 2: Respond in the following format:

**Detected Emotion:** <emotion word>

**🧠 THERAPEUTIC RESPONSE:**
[Validate user's emotions and offer human-like compassion and CBT-based therapy.]

**💡 DAILY WELLNESS TIPS:**
[List 4–5 short, helpful wellness tips like journaling, breathing, etc.]
"""

    response = model.generate_content([prompt, user_input]).text
    chat_history.append(("ai", response))

    if show_history:
        formatted = ""
        for sender, msg in chat_history:
            if sender == "user":
                formatted += f"<div class='user-msg'>🧍‍♀️ <b>You:</b><br>{msg}</div>\n"
            else:
                msg = msg.replace("**", "")
                formatted += f"<div class='ai-msg'>🤖 <b>MindHeal:</b><br>{msg}</div>\n"
        return formatted
    else:
        return f"<div class='ai-msg'><b>MindHeal:</b><br>{response.replace('**', '')}</div>"

# ✅ Gradio UI
with gr.Blocks(
    title="MindHeal: AI Therapist",
    css="""
/* Chat Bubble Styles */
.user-msg {
    background-color: #f3f4f6;
    padding: 12px 16px;
    border-radius: 20px;
    margin: 10px 0;
    max-width: 90%;
    text-align: left;
    color: #1f2937;
    font-size: 1rem;
    font-family: 'Segoe UI', sans-serif;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}
.ai-msg {
    background-color: #eef2ff;
    padding: 12px 16px;
    border-radius: 20px;
    margin: 10px 0;
    max-width: 90%;
    text-align: left;
    color: #1e3a8a;
    font-size: 1rem;
    font-family: 'Segoe UI', sans-serif;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
}
body, .gradio-container {
    background: linear-gradient(to bottom right, #1e3a8a, #1e40af);
    font-family: 'Segoe UI', sans-serif;
    padding: 20px;
}
.gr-button {
    background: linear-gradient(to right, #6366f1, #8b5cf6);
    color: white;
    font-weight: 600;
    font-size: 1rem;
    border-radius: 14px;
    padding: 14px 32px;
    box-shadow: 0 4px 20px rgba(131, 94, 246, 0.4);
    transition: all 0.3s ease;
}
.gr-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 28px rgba(131, 94, 246, 0.5);
}
textarea::placeholder {
    color: #94a3b8;
    font-style: italic;
}
"""
) as app:

    gr.Markdown("""
# 🧘‍♀️ <span style="color:#f0f9ff">MindHeal: AI Therapy Companion</span> 💚  
### <span style="color:#cbd5e1">Human-like emotional support for anxiety, stress, burnout, and more — 24/7.</span>
""")

    with gr.Row():
        user_input = gr.Textbox(
            lines=4,
            placeholder="🌱 What's on your mind? e.g. I'm overwhelmed with studies...",
            label="💬 Share your thoughts"
        )
        show_history = gr.Checkbox(label="🕘 Show Conversation History", value=True)

    output = gr.HTML()

    send_btn = gr.Button("Send 🧠")
    send_btn.click(fn=therapy_chat, inputs=[user_input, show_history], outputs=output)

app.launch()
