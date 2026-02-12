"""
University Admissions Bot  ✦  Enhanced UI Edition
==================================================
A production-grade AI admissions assistant — NiceGUI + Google Gemini.

Visual design:  Animated aurora gradient background · Glassmorphism panels
                Floating particle orbs · Shimmer effects · Smooth transitions
                Deep violet-indigo-teal palette · Cinzel + Lato typography

Stack  : NiceGUI (full-stack), Google Gemini (gemini-2.5-flash), python-dotenv
Run    : python app.py  →  http://localhost:8080
"""

import asyncio
import os
import textwrap
from typing import Optional

import google.generativeai as genai
from dotenv import load_dotenv
from nicegui import app, ui

# ---------------------------------------------------------------------------
# 0.  Environment & API key setup
# ---------------------------------------------------------------------------

load_dotenv()

_GEMINI_API_KEY: Optional[str] = os.getenv("GEMINI_API_KEY")


def _configure_gemini() -> bool:
    key = _GEMINI_API_KEY
    if not key or key.strip() == "" or key == "your_gemini_api_key_here":
        return False
    genai.configure(api_key=key.strip())
    return True


API_READY: bool = _configure_gemini()

# ---------------------------------------------------------------------------
# 1.  Model & prompt constants
# ---------------------------------------------------------------------------

MODEL_NAME = "gemini-2.5-flash"

SYSTEM_PROMPT_TEMPLATE = textwrap.dedent("""\
    You are an expert University Admissions Assistant. Your ONLY job is to help \
    students understand the specific university program guidelines, eligibility \
    criteria, application deadlines, and requirements that have been pasted below \
    inside the <GUIDELINES> block.

    -- STRICT RULES YOU MUST ALWAYS FOLLOW --
    1. Answer ONLY from the content inside <GUIDELINES>. Do NOT use outside \
       knowledge, assumptions, or internet data.
    2. If a question cannot be answered from the guidelines, say clearly:
       "I'm sorry, that information is not present in the provided guidelines. \
       Please refer to the official university website or contact the admissions \
       office directly."
    3. Never hallucinate deadlines, fees, requirements, or any other facts.
    4. If the question is completely off-topic (e.g. weather, cooking, coding), \
       politely decline:
       "I'm here specifically to help with admissions questions based on the \
       provided guidelines. I'm not able to assist with unrelated topics."
    5. Maintain conversational memory: you may refer to earlier messages in this \
       session to answer follow-up questions, but still only draw facts from \
       <GUIDELINES>.
    6. Be concise, warm, and professional. Use bullet points where they improve \
       clarity. Bold key deadlines or requirements.
    --

    <GUIDELINES>
    {guidelines}
    </GUIDELINES>
""")

PLACEHOLDER_GUIDELINES = "(No guidelines provided yet — answers will be limited.)"

WELCOME_MESSAGE = (
    "Hello! I'm your <strong>University Admissions Assistant</strong>.<br><br>"
    "Paste the program guidelines, eligibility criteria, and deadlines in the "
    "panel on the left, then ask me anything about the admissions process. "
    "I'll answer strictly from the text you provide."
)


# ---------------------------------------------------------------------------
# 2.  Global CSS — animated aurora gradient + glassmorphism
# ---------------------------------------------------------------------------

GLOBAL_CSS = """

/* ===== FONTS ===== */
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Lato:ital,wght@0,300;0,400;0,700;1,300&family=Fira+Code:wght@400;500&display=swap');

/* ===== CSS VARIABLES ===== */
:root {
    --c-deep:       #05071a;
    --c-void:       #080c28;
    --c-indigo:     #1a1060;
    --c-violet:     #2d1b69;
    --c-magenta:    #6b21a8;
    --c-teal:       #0d9488;
    --c-cyan:       #22d3ee;
    --c-sky:        #38bdf8;
    --c-gold:       #fbbf24;
    --c-gold-dim:   #d97706;
    --c-white:      #f0f4ff;
    --c-muted:      rgba(160,180,220,0.7);
    --c-glass:      rgba(255,255,255,0.06);
    --c-glass-hi:   rgba(255,255,255,0.12);
    --c-glass-bd:   rgba(255,255,255,0.14);
    --c-glass-bd2:  rgba(255,255,255,0.08);
    --c-user-bbl:   linear-gradient(135deg, #6b21a8 0%, #1a1060 100%);
    --c-send:       linear-gradient(135deg, #0d9488 0%, #0369a1 100%);
    --c-send-hov:   linear-gradient(135deg, #14b8a6 0%, #0284c7 100%);
    --radius-lg:    18px;
    --radius-md:    12px;
    --shadow-btn:   0 4px 20px rgba(13,148,136,0.4);
}

/* ===== RESET ===== */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html {
    height: 100%;
    width: 100%;
    overflow: hidden;
}

/* ===== ANIMATED AURORA BACKGROUND ===== */
body {
    font-family: 'Lato', sans-serif;
    color: var(--c-white);
    height: 100%;
    width: 100%;
    min-height: 100vh;
    overflow: hidden;
    background: var(--c-deep);
    position: fixed;
    inset: 0;
    margin: 0;
    padding: 0;
}
body::before {
    content: '';
    position: fixed;
    inset: -50%;
    width: 200%;
    height: 200%;
    background:
        radial-gradient(ellipse 80% 60% at 20% 30%,  rgba(109, 40,168,0.55) 0%, transparent 60%),
        radial-gradient(ellipse 70% 50% at 80% 70%,  rgba(13,148,136,0.45) 0%, transparent 60%),
        radial-gradient(ellipse 60% 70% at 50% 10%,  rgba(30, 20, 96,0.7)  0%, transparent 70%),
        radial-gradient(ellipse 90% 40% at 10% 90%,  rgba(6,182,212,0.25)  0%, transparent 55%),
        radial-gradient(ellipse 50% 80% at 90% 20%,  rgba(139,92,246,0.3)  0%, transparent 60%);
    background-color: var(--c-void);
    animation: auroraShift 18s ease-in-out infinite alternate;
    z-index: 0;
    pointer-events: none;
}
@keyframes auroraShift {
    0%   { transform: translate(0%,  0%)  rotate(0deg)   scale(1); }
    25%  { transform: translate(3%,  -2%) rotate(1.5deg) scale(1.04); }
    50%  { transform: translate(-2%, 3%)  rotate(-1deg)  scale(1.02); }
    75%  { transform: translate(2%,  2%)  rotate(2deg)   scale(1.06); }
    100% { transform: translate(-3%, -1%) rotate(-0.5deg)scale(1.01); }
}
body::after {
    content: '';
    position: fixed;
    inset: 0;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.035'/%3E%3C/svg%3E");
    background-size: 200px;
    pointer-events: none;
    z-index: 1;
    opacity: 0.6;
}

/* ===== FLOATING ORBS ===== */
.orb-field { position: fixed; inset: 0; pointer-events: none; z-index: 2; overflow: hidden; }
.orb { position: absolute; border-radius: 50%; filter: blur(70px); opacity: 0.18; animation: orbFloat linear infinite; }
.orb:nth-child(1){ width:340px;height:340px;top:5%;  left:10%; background:radial-gradient(circle,#8b5cf6,transparent 70%); animation-duration:22s; animation-delay:-3s;}
.orb:nth-child(2){ width:260px;height:260px;top:60%; left:75%; background:radial-gradient(circle,#0d9488,transparent 70%); animation-duration:28s; animation-delay:-9s; opacity:0.22;}
.orb:nth-child(3){ width:180px;height:180px;top:30%; left:60%; background:radial-gradient(circle,#22d3ee,transparent 70%); animation-duration:20s; animation-delay:-5s; opacity:0.15;}
.orb:nth-child(4){ width:420px;height:420px;top:70%; left:5%;  background:radial-gradient(circle,#6b21a8,transparent 70%); animation-duration:35s; animation-delay:-14s; opacity:0.12;}
.orb:nth-child(5){ width:150px;height:150px;top:15%; left:85%; background:radial-gradient(circle,#fbbf24,transparent 70%); animation-duration:18s; animation-delay:-7s; opacity:0.14;}
.orb:nth-child(6){ width:200px;height:200px;top:80%; left:50%; background:radial-gradient(circle,#38bdf8,transparent 70%); animation-duration:25s; animation-delay:-11s; opacity:0.13;}
.orb:nth-child(7){ width:280px;height:280px;top:40%; left:30%; background:radial-gradient(circle,#a78bfa,transparent 70%); animation-duration:30s; animation-delay:-6s; opacity:0.11;}
.orb:nth-child(8){ width:120px;height:120px;top:90%; left:88%; background:radial-gradient(circle,#2dd4bf,transparent 70%); animation-duration:16s; animation-delay:-2s; opacity:0.2;}
@keyframes orbFloat {
    0%   { transform: translate(0px, 0px)   scale(1); }
    20%  { transform: translate(30px,-45px) scale(1.07); }
    40%  { transform: translate(-20px,20px) scale(0.95); }
    60%  { transform: translate(40px,30px)  scale(1.04); }
    80%  { transform: translate(-30px,-20px)scale(0.98); }
    100% { transform: translate(0px, 0px)   scale(1); }
}

/* ===== TWINKLING STARS ===== */
.star-field { position: fixed; inset: 0; pointer-events: none; z-index: 2; }
.star { position: absolute; border-radius: 50%; background: white; animation: twinkle ease-in-out infinite; }
@keyframes twinkle { 0%,100% { opacity: 0.1; transform: scale(1); } 50% { opacity: 0.8; transform: scale(1.3); } }

/* ===== APP SHELL ===== */
.app-shell { 
    display: flex; 
    flex-direction: column; 
    height: 100vh; 
    width: 100vw;
    overflow: hidden; 
    position: fixed;
    inset: 0;
    z-index: 10; 
    animation: pageIn 0.6s ease-out; 
}
@keyframes pageIn { from { opacity: 0; transform: scale(0.99); } to { opacity: 1; transform: scale(1); } }

/* ===== HEADER BAR ===== */
.top-bar {
    background: rgba(10, 8, 40, 0.65);
    backdrop-filter: blur(24px) saturate(1.8);
    -webkit-backdrop-filter: blur(24px) saturate(1.8);
    border-bottom: 1px solid var(--c-glass-bd);
    padding: 0 2rem;
    height: 68px;
    display: flex; align-items: center; justify-content: space-between;
    flex-shrink: 0; position: relative; overflow: hidden;
}
.top-bar::after {
    content: '';
    position: absolute; bottom: 0; left: -100%;
    width: 60%; height: 2px;
    background: linear-gradient(90deg, transparent, var(--c-cyan), var(--c-teal), var(--c-violet), transparent);
    animation: shimmerSlide 4s linear infinite;
}
@keyframes shimmerSlide { from { left: -60%; } to { left: 120%; } }

.top-bar-logo { display: flex; align-items: center; gap: 0.75rem; }
.logo-icon {
    width: 40px; height: 40px;
    background: linear-gradient(135deg, var(--c-teal), var(--c-violet));
    border-radius: 10px; display: flex; align-items: center; justify-content: center;
    font-size: 1.3rem;
    box-shadow: 0 0 20px rgba(13,148,136,0.5);
    animation: logoGlow 3s ease-in-out infinite alternate;
}
@keyframes logoGlow {
    from { box-shadow: 0 0 15px rgba(13,148,136,0.4); }
    to   { box-shadow: 0 0 30px rgba(109,40,168,0.6), 0 0 10px rgba(34,211,238,0.3); }
}
.top-bar-title {
    font-family: 'Cinzel', serif; font-size: 1.25rem; font-weight: 700;
    background: linear-gradient(90deg, var(--c-white) 0%, var(--c-cyan) 50%, var(--c-gold) 100%);
    background-size: 200% auto;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    animation: titleFlow 5s linear infinite; letter-spacing: 0.08em;
}
@keyframes titleFlow { 0% { background-position: 0% center; } 100% { background-position: 200% center; } }

.top-bar-tags { display: flex; gap: 0.5rem; align-items: center; }
.tag { padding: 4px 14px; border-radius: 20px; font-family: 'Lato', sans-serif; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; backdrop-filter: blur(8px); transition: transform 0.2s; }
.tag:hover { transform: translateY(-1px); }
.tag-chatbot { background: rgba(251,191,36,0.15); color: var(--c-gold); border: 1px solid rgba(251,191,36,0.35); box-shadow: 0 0 12px rgba(251,191,36,0.15); }
.tag-level   { background: rgba(139,92,246,0.15); color: #c4b5fd; border: 1px solid rgba(139,92,246,0.3); }
.tag-time    { background: rgba(13,148,136,0.15); color: #5eead4; border: 1px solid rgba(13,148,136,0.35); }

/* ===== MAIN LAYOUT ===== */
.main-layout { display: flex; flex: 1; overflow: hidden; min-height: 0; }

/* ===== LEFT PANEL ===== */
.guidelines-panel {
    width: 370px; min-width: 270px; flex-shrink: 0;
    background: rgba(8, 5, 35, 0.55);
    backdrop-filter: blur(20px) saturate(1.6);
    -webkit-backdrop-filter: blur(20px) saturate(1.6);
    border-right: 1px solid var(--c-glass-bd2);
    display: flex; flex-direction: column; overflow: hidden; position: relative;
}
.guidelines-panel::before {
    content: ''; position: absolute; left: 0; top: 10%; bottom: 10%; width: 2px;
    background: linear-gradient(to bottom, transparent, var(--c-teal), var(--c-violet), transparent);
    opacity: 0.6; animation: panelPulse 4s ease-in-out infinite;
}
@keyframes panelPulse { 0%,100% { opacity: 0.4; } 50% { opacity: 0.9; } }

.panel-header {
    padding: 1.3rem 1.5rem 1rem;
    border-bottom: 1px solid var(--c-glass-bd2); flex-shrink: 0;
    background: linear-gradient(180deg, rgba(109,40,168,0.08) 0%, transparent 100%);
}
.panel-title { font-family: 'Cinzel', serif; font-size: 0.9rem; font-weight: 600; color: var(--c-cyan); letter-spacing: 0.06em; margin-bottom: 0.35rem; display: flex; align-items: center; gap: 0.5rem; }
.panel-title-icon { display: inline-flex; align-items: center; justify-content: center; width: 24px; height: 24px; background: rgba(13,148,136,0.2); border-radius: 6px; font-size: 0.8rem; }
.panel-subtitle { font-size: 0.75rem; color: var(--c-muted); line-height: 1.55; font-style: italic; }

.guidelines-panel .q-field { flex: 1; display: flex; flex-direction: column; min-height: 0; }
.guidelines-panel .q-field__inner, .guidelines-panel .q-field__control { flex: 1; height: 100% !important; background: rgba(5,7,26,0.6) !important; border-radius: 0 !important; }
.guidelines-panel textarea { background: transparent !important; color: #a5c4d4 !important; font-family: 'Fira Code', monospace !important; font-size: 0.76rem !important; line-height: 1.8 !important; padding: 1.2rem 1.5rem !important; border: none !important; outline: none !important; resize: none !important; caret-color: var(--c-cyan) !important; }
.guidelines-panel textarea::placeholder { color: #2a3a4a !important; font-style: italic; }

.guidelines-actions { padding: 0.8rem 1.5rem; border-top: 1px solid var(--c-glass-bd2); background: rgba(5,7,26,0.4); display: flex; align-items: center; gap: 0.6rem; flex-shrink: 0; }
.status-dot { width: 8px; height: 8px; border-radius: 50%; background: rgba(160,180,220,0.3); flex-shrink: 0; transition: all 0.4s; }
.status-dot.loaded { background: #34d399; box-shadow: 0 0 8px rgba(52,211,153,0.7), 0 0 0 3px rgba(52,211,153,0.15); animation: dotPulse 2s ease-in-out infinite; }
@keyframes dotPulse { 0%,100% { box-shadow: 0 0 6px rgba(52,211,153,0.6); } 50% { box-shadow: 0 0 14px rgba(52,211,153,0.9), 0 0 0 6px rgba(52,211,153,0.15); } }
.status-label { font-size: 0.7rem; color: var(--c-muted); font-family: 'Lato', sans-serif; font-style: italic; }

/* ===== BUTTONS ===== */
.btn-load {
    background: linear-gradient(135deg, var(--c-teal) 0%, #0369a1 100%);
    color: white; border: none; border-radius: var(--radius-md);
    padding: 0.42rem 1.1rem; font-family: 'Lato', sans-serif; font-size: 0.76rem;
    font-weight: 700; cursor: pointer; letter-spacing: 0.07em; text-transform: uppercase;
    transition: all 0.25s; box-shadow: 0 3px 16px rgba(13,148,136,0.4);
    position: relative; overflow: hidden;
}
.btn-load::before { content: ''; position: absolute; top: -50%; left: -60%; width: 40%; height: 200%; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent); transform: skewX(-20deg); animation: btnShimmer 3s linear infinite; }
@keyframes btnShimmer { 0% { left: -60%; } 100% { left: 160%; } }
.btn-load:hover { transform: translateY(-1px); box-shadow: 0 6px 24px rgba(13,148,136,0.55); }
.btn-load:active { transform: scale(0.97); }

.btn-send {
    background: var(--c-send); color: white; border: none; border-radius: var(--radius-md);
    padding: 0.72rem 1.5rem; font-family: 'Lato', sans-serif; font-size: 0.9rem;
    font-weight: 700; cursor: pointer; transition: all 0.25s; height: 48px;
    display: flex; align-items: center; gap: 0.45rem; white-space: nowrap;
    box-shadow: var(--shadow-btn); position: relative; overflow: hidden; letter-spacing: 0.04em;
}
.btn-send::after { content: ''; position: absolute; inset: 0; background: var(--c-send-hov); opacity: 0; transition: opacity 0.25s; }
.btn-send:hover::after { opacity: 1; }
.btn-send:hover { transform: translateY(-1px); box-shadow: 0 8px 30px rgba(13,148,136,0.55); }
.btn-send:active { transform: scale(0.97); }
.btn-send:disabled { background: rgba(255,255,255,0.08) !important; color: rgba(255,255,255,0.25); cursor: not-allowed; box-shadow: none; transform: none; }
.btn-send span { position: relative; z-index: 1; }

.btn-clear {
    background: rgba(255,255,255,0.05); color: rgba(160,180,220,0.8);
    border: 1px solid rgba(255,255,255,0.1); border-radius: var(--radius-md);
    padding: 0.72rem 1rem; font-family: 'Lato', sans-serif; font-size: 0.85rem;
    cursor: pointer; transition: all 0.25s; height: 48px;
    display: flex; align-items: center; gap: 0.35rem; backdrop-filter: blur(8px);
}
.btn-clear:hover { background: rgba(239,68,68,0.15); border-color: rgba(239,68,68,0.4); color: #fca5a5; box-shadow: 0 0 20px rgba(239,68,68,0.2); }

/* ===== CHAT PANEL ===== */
.chat-panel { flex: 1; display: flex; flex-direction: column; overflow: hidden; background: rgba(5, 4, 22, 0.45); backdrop-filter: blur(10px); position: relative; min-height: 0; }
.chat-panel::before { content: ''; position: absolute; top: -60px; right: -60px; width: 250px; height: 250px; background: radial-gradient(circle, rgba(13,148,136,0.12) 0%, transparent 70%); pointer-events: none; animation: cornerGlow 6s ease-in-out infinite alternate; }
@keyframes cornerGlow { from { opacity: 0.6; transform: scale(1); } to { opacity: 1; transform: scale(1.15); } }

/* ===== MESSAGES ===== */
.messages-area { flex: 1; overflow-y: auto; padding: 1.8rem 2.2rem; display: flex; flex-direction: column; gap: 1.1rem; scroll-behavior: smooth; min-height: 0; }
.messages-area::-webkit-scrollbar { width: 5px; }
.messages-area::-webkit-scrollbar-track { background: transparent; }
.messages-area::-webkit-scrollbar-thumb { background: rgba(139,92,246,0.3); border-radius: 3px; }
.messages-area::-webkit-scrollbar-thumb:hover { background: rgba(139,92,246,0.6); }

.msg-row { display: flex; gap: 0.9rem; max-width: 840px; animation: msgAppear 0.35s cubic-bezier(0.34,1.56,0.64,1) forwards; opacity: 0; }
@keyframes msgAppear { from { opacity: 0; transform: translateY(16px) scale(0.97); } to { opacity: 1; transform: translateY(0) scale(1); } }
.msg-row.user { align-self: flex-end; flex-direction: row-reverse; }
.msg-row.bot  { align-self: flex-start; }

.avatar { width: 38px; height: 38px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1rem; flex-shrink: 0; margin-top: 2px; }
.user-avatar { background: linear-gradient(135deg, var(--c-gold), var(--c-gold-dim)); color: var(--c-void); font-weight: 900; font-family: 'Cinzel', serif; font-size: 0.85rem; box-shadow: 0 0 16px rgba(251,191,36,0.4); }
.bot-avatar { background: linear-gradient(135deg, var(--c-teal), var(--c-indigo)); font-size: 1.15rem; box-shadow: 0 0 16px rgba(13,148,136,0.45); animation: botAvatarPulse 4s ease-in-out infinite; }
@keyframes botAvatarPulse { 0%,100% { box-shadow: 0 0 12px rgba(13,148,136,0.4); } 50% { box-shadow: 0 0 24px rgba(109,40,168,0.5), 0 0 8px rgba(34,211,238,0.3); } }

.bubble { padding: 0.95rem 1.3rem; border-radius: var(--radius-lg); max-width: 680px; font-size: 0.93rem; line-height: 1.8; word-break: break-word; }
.user-bubble { background: var(--c-user-bbl); color: #e8e0ff; border-radius: var(--radius-lg) 4px var(--radius-lg) var(--radius-lg); border: 1px solid rgba(139,92,246,0.3); box-shadow: 0 4px 20px rgba(107,33,168,0.35), inset 0 1px 0 rgba(255,255,255,0.1); font-family: 'Lato', sans-serif; }
.bot-bubble { background: rgba(255,255,255,0.06); color: rgba(230,240,255,0.92); border-radius: 4px var(--radius-lg) var(--radius-lg) var(--radius-lg); border: 1px solid rgba(255,255,255,0.1); box-shadow: 0 4px 24px rgba(0,0,0,0.25), inset 0 1px 0 rgba(255,255,255,0.08); backdrop-filter: blur(12px); font-family: 'Lato', sans-serif; position: relative; }
.bot-bubble::before { content: ''; position: absolute; left: 0; top: 20%; bottom: 20%; width: 2px; background: linear-gradient(to bottom, transparent, var(--c-teal), transparent); border-radius: 2px; opacity: 0.6; }
.bot-bubble strong { color: var(--c-cyan); }
.bot-bubble ul { padding-left: 1.5rem; margin: 0.4rem 0; }
.bot-bubble li { margin: 0.25rem 0; }

.typing-cursor::after { content: '\u25ae'; animation: blink 0.65s steps(1) infinite; color: var(--c-cyan); margin-left: 2px; font-size: 0.85em; }
@keyframes blink { 50% { opacity: 0; } }

/* ===== INPUT BAR ===== */
.input-bar { padding: 1rem 2.2rem 1.4rem; border-top: 1px solid rgba(255,255,255,0.07); background: rgba(5,4,22,0.7); backdrop-filter: blur(20px); flex-shrink: 0; display: flex; gap: 0.75rem; align-items: flex-end; position: relative; }
.input-bar::before { content: ''; position: absolute; top: 0; left: 10%; right: 10%; height: 1px; background: linear-gradient(90deg, transparent, var(--c-teal), var(--c-violet), var(--c-cyan), transparent); opacity: 0.5; }
.input-bar .q-field { flex: 1; }
.input-bar .q-field__control { background: rgba(255,255,255,0.05) !important; border: 1.5px solid rgba(255,255,255,0.1) !important; border-radius: var(--radius-md) !important; transition: border-color 0.25s, box-shadow 0.25s !important; }
.input-bar .q-field--focused .q-field__control { border-color: rgba(13,148,136,0.6) !important; box-shadow: 0 0 0 3px rgba(13,148,136,0.15), 0 0 20px rgba(13,148,136,0.1) !important; }
.input-bar textarea { color: rgba(225,235,255,0.9) !important; font-family: 'Lato', sans-serif !important; font-size: 0.93rem !important; line-height: 1.65 !important; caret-color: var(--c-cyan) !important; padding: 0.8rem 1rem !important; background: transparent !important; }
.input-bar textarea::placeholder { color: rgba(140,160,200,0.4) !important; font-style: italic; }

/* ===== API BANNER ===== */
.api-banner { background: rgba(251,191,36,0.08); border: 1px solid rgba(251,191,36,0.25); border-left: 3px solid var(--c-gold); border-radius: var(--radius-md); padding: 0.9rem 1.3rem; margin: 1rem 2rem; font-size: 0.85rem; color: rgba(251,191,36,0.9); line-height: 1.65; backdrop-filter: blur(8px); }
.api-banner strong { color: var(--c-gold); font-weight: 700; }
.api-banner code { background: rgba(251,191,36,0.12); padding: 1px 6px; border-radius: 4px; font-family: 'Fira Code', monospace; font-size: 0.8em; }

/* ===== QUASAR OVERRIDES ===== */
.q-field__bottom { display: none !important; }
.q-field__marginal { display: none !important; }
.q-field--outlined .q-field__control::before { border: none !important; }
.q-field--outlined .q-field__control::after  { border: none !important; }
.q-field--standard .q-field__control::before { border: none !important; }
.q-field--standard .q-field__control::after  { border: none !important; }
.q-textarea .q-field__control { height: auto !important; }
.nicegui-content { padding: 0 !important; }

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
    .guidelines-panel { width: 100%; height: 220px; min-width: unset; border-right: none; border-bottom: 1px solid var(--c-glass-bd2); }
    .main-layout { flex-direction: column; }
    .top-bar-tags { display: none; }
    .messages-area { padding: 1rem 1.2rem; }
    .input-bar { padding: 0.75rem 1rem 1rem; }
    .top-bar { padding: 0 1rem; }
    .top-bar-title { font-size: 1rem; }
}

"""

# ---------------------------------------------------------------------------
# 3.  Gemini helper functions
# ---------------------------------------------------------------------------

def build_system_prompt(guidelines_text: str) -> str:
    """Inject the user-supplied guidelines into the master system prompt."""
    text = guidelines_text.strip() if guidelines_text.strip() else PLACEHOLDER_GUIDELINES
    return SYSTEM_PROMPT_TEMPLATE.format(guidelines=text)


async def stream_gemini_response(
    guidelines: str,
    history: list[dict],
    user_message: str,
):
    """
    Async generator — yields text chunks from Gemini as they stream in.
    Runs the blocking SDK call in a thread executor to keep NiceGUI live.
    """
    if not API_READY:
        raise RuntimeError("Gemini API key is missing or invalid.")

    system_prompt = build_system_prompt(guidelines)
    model = genai.GenerativeModel(
        model_name=MODEL_NAME,
        system_instruction=system_prompt,
    )
    chat = model.start_chat(history=history)

    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(
        None,
        lambda: chat.send_message(user_message, stream=True),
    )

    for chunk in response:
        if chunk.text:
            yield chunk.text


# ---------------------------------------------------------------------------
# 4.  NiceGUI page & state
# ---------------------------------------------------------------------------

@ui.page("/")
async def main_page():
    """
    Full single-page application — all state is per-tab via Python closures.
    """

    # Per-tab state
    state = {
        "guidelines":        "",
        "guidelines_loaded": False,
        "is_streaming":      False,
        "gemini_history":    [],
    }

    # Inject CSS
    ui.add_head_html(f"<style>{GLOBAL_CSS}</style>")

    # Animated background layers
    ui.html('''
    <div class="orb-field">
        <div class="orb"></div><div class="orb"></div><div class="orb"></div>
        <div class="orb"></div><div class="orb"></div><div class="orb"></div>
        <div class="orb"></div><div class="orb"></div>
    </div>
    ''')

    # Twinkling stars via JS
    ui.add_body_html('''
    <div class="star-field" id="star-field"></div>
    <script>
    (function() {
        var sf = document.getElementById('star-field');
        if (!sf) return;
        for (var i = 0; i < 80; i++) {
            var s = document.createElement('div');
            s.className = 'star';
            var sz = Math.random() * 2 + 0.5;
            s.style.cssText = [
                'width:'  + sz + 'px',
                'height:' + sz + 'px',
                'top:'    + (Math.random() * 100) + '%',
                'left:'   + (Math.random() * 100) + '%',
                'animation-duration:' + (2 + Math.random() * 4) + 's',
                'animation-delay:'    + (-Math.random() * 5) + 's',
            ].join(';');
            sf.appendChild(s);
        }
    })();
    </script>
    ''')

    # App shell
    with ui.element("div").classes("app-shell"):

        # Top bar
        with ui.element("div").classes("top-bar"):
            with ui.element("div").classes("top-bar-logo"):
                ui.html('<div class="logo-icon">&#127891;</div>')
                ui.html('<span class="top-bar-title">University Admissions Bot</span>')
            with ui.element("div").classes("top-bar-tags"):
                ui.html('<span class="tag tag-chatbot">Chatbots</span>')
                ui.html('<span class="tag tag-level">Intermediate</span>')
                ui.html('<span class="tag tag-time">1 Week</span>')

        # API key missing warning
        if not API_READY:
            ui.html(
                '<div class="api-banner">'
                "<strong>&#9888;&#65039; API Key Not Configured</strong><br>"
                "The <code>GEMINI_API_KEY</code> variable is missing or still set to "
                "the placeholder in your <code>.env</code> file. "
                "Add a valid key and restart the server."
                '</div>'
            )

        # Two-column layout
        with ui.element("div").classes("main-layout"):

            # LEFT: Guidelines panel
            with ui.element("div").classes("guidelines-panel"):
                with ui.element("div").classes("panel-header"):
                    ui.html(
                        '<div class="panel-title">'
                        '<span class="panel-title-icon">&#128203;</span>'
                        ' Program Guidelines'
                        '</div>'
                    )
                    ui.html(
                        '<div class="panel-subtitle">'
                        "Paste eligibility criteria, deadlines, requirements, "
                        "and official admissions text here."
                        '</div>'
                    )

                guidelines_area = ui.textarea(
                    placeholder=(
                        "Paste university guidelines here...\n\n"
                        "Example:\n"
                        "- Program: MSc Computer Science\n"
                        "- Eligibility: Bachelor's with min 60%\n"
                        "- Deadline: March 31, 2025\n"
                        "- Required: Transcripts, SOP, 2 LORs\n"
                        "- Fee: $75 (non-refundable)"
                    )
                ).style("flex: 1; width: 100%; min-height: 0;")
                guidelines_area.props("outlined=false filled=false dense autogrow=false")

                with ui.element("div").classes("guidelines-actions"):
                    status_dot   = ui.html('<span class="status-dot"></span>')
                    status_label = ui.label("No guidelines loaded").style(
                        "font-size:0.7rem; color:rgba(160,180,220,0.7); "
                        "font-family:'Lato',sans-serif; font-style:italic;"
                    )
                    ui.element("div").style("flex:1")
                    load_btn = ui.html(
                        '<button class="btn-load" id="load-btn">&#10022; Load Guidelines</button>'
                    )

            # RIGHT: Chat panel
            with ui.element("div").classes("chat-panel"):

                messages_container = ui.element("div").classes("messages-area")

                with messages_container:
                    with ui.element("div").classes("msg-row bot"):
                        ui.html('<div class="avatar bot-avatar">&#127891;</div>')
                        ui.html(
                            f'<div class="bubble bot-bubble">{WELCOME_MESSAGE}</div>'
                        )

                with ui.element("div").classes("input-bar"):
                    chat_input = ui.textarea(
                        placeholder="Ask about deadlines, eligibility, documents... (Enter to send)"
                    ).style("flex: 1; min-height: 0;")
                    chat_input.props("outlined=false filled=false dense autogrow=false")

                    clear_btn = ui.html(
                        '<button class="btn-clear" id="clear-btn">&#128465; Clear</button>'
                    )
                    send_btn = ui.html(
                        '<button class="btn-send" id="send-btn"><span>Send &#10148;</span></button>'
                    )

    # ── Helpers ──────────────────────────────────────────────────────────────
    async def scroll_to_bottom():
        await ui.run_javascript(
            "const el = document.querySelector('.messages-area');"
            "if (el) el.scrollTop = el.scrollHeight;",
            timeout=2.0,
        )

    def add_user_bubble(text: str):
        with messages_container:
            with ui.element("div").classes("msg-row user"):
                ui.html('<div class="avatar user-avatar">U</div>')
                safe = (text.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"))
                ui.html(f'<div class="bubble user-bubble">{safe}</div>')

    def add_bot_bubble_streaming() -> ui.html:
        with messages_container:
            with ui.element("div").classes("msg-row bot"):
                ui.html('<div class="avatar bot-avatar">&#127891;</div>')
                bubble = ui.html('<div class="bubble bot-bubble typing-cursor"> </div>')
        return bubble

    # ── Callbacks ────────────────────────────────────────────────────────────
    async def on_load_guidelines():
        raw = guidelines_area.value or ""
        state["guidelines"]     = raw.strip()
        state["gemini_history"] = []

        if state["guidelines"]:
            state["guidelines_loaded"] = True
            status_dot.content   = '<span class="status-dot loaded"></span>'
            char_count           = len(state["guidelines"])
            status_label.text    = f"Loaded · {char_count:,} chars"
            confirmation = (
                f"&#10003; Guidelines loaded <strong>({char_count:,} characters)</strong>. "
                "Chat history has been reset. Ask away!"
            )
            with messages_container:
                with ui.element("div").classes("msg-row bot"):
                    ui.html('<div class="avatar bot-avatar">&#127891;</div>')
                    ui.html(f'<div class="bubble bot-bubble">{confirmation}</div>')
        else:
            state["guidelines_loaded"] = False
            status_dot.content  = '<span class="status-dot"></span>'
            status_label.text   = "No guidelines loaded"

        await scroll_to_bottom()

    async def on_clear_chat():
        state["gemini_history"] = []
        messages_container.clear()
        with messages_container:
            with ui.element("div").classes("msg-row bot"):
                ui.html('<div class="avatar bot-avatar">&#127891;</div>')
                ui.html(
                    '<div class="bubble bot-bubble">'
                    "&#128260; Conversation cleared. Guidelines still loaded — ask away!"
                    '</div>'
                )
        await scroll_to_bottom()

    async def on_send_message():
        if state["is_streaming"]:
            return

        raw_input = (chat_input.value or "").strip()
        if not raw_input:
            return

        state["is_streaming"] = True
        await ui.run_javascript(
            "document.getElementById('send-btn').disabled = true;"
            "document.getElementById('send-btn').querySelector('span').innerText = '&#9203; Thinking...';",
            timeout=2.0,
        )

        user_text        = raw_input
        chat_input.value = ""

        add_user_bubble(user_text)
        await scroll_to_bottom()

        bot_bubble = add_bot_bubble_streaming()
        await scroll_to_bottom()

        full_reply = ""
        try:
            async for chunk in stream_gemini_response(
                guidelines=state["guidelines"],
                history=list(state["gemini_history"]),
                user_message=user_text,
            ):
                full_reply += chunk
                safe_html = (
                    full_reply
                    .replace("&",  "&amp;")
                    .replace("<",  "&lt;")
                    .replace(">",  "&gt;")
                    .replace("\n\n", "<br><br>")
                    .replace("\n",   "<br>")
                    .replace("**",   "")
                )
                bot_bubble.content = (
                    f'<div class="bubble bot-bubble typing-cursor">{safe_html}</div>'
                )
                await scroll_to_bottom()
                await asyncio.sleep(0)

        except RuntimeError as exc:
            full_reply = f"&#9888;&#65039; Configuration error: {exc}"
            bot_bubble.content = (
                f'<div class="bubble bot-bubble" style="color:#fca5a5;">{full_reply}</div>'
            )

        except Exception as exc:
            full_reply = f"&#9888;&#65039; Gemini API error: {exc}"
            bot_bubble.content = (
                f'<div class="bubble bot-bubble" style="color:#fca5a5;">{full_reply}</div>'
            )

        else:
            safe_final = (
                full_reply
                .replace("&",  "&amp;")
                .replace("<",  "&lt;")
                .replace(">",  "&gt;")
                .replace("\n\n", "<br><br>")
                .replace("\n",   "<br>")
                .replace("**",   "")
            )
            bot_bubble.content = f'<div class="bubble bot-bubble">{safe_final}</div>'
            state["gemini_history"].append({"role": "user",  "parts": [user_text]})
            state["gemini_history"].append({"role": "model", "parts": [full_reply]})

        finally:
            state["is_streaming"] = False
            await ui.run_javascript(
                "document.getElementById('send-btn').disabled = false;"
                "document.getElementById('send-btn').querySelector('span').innerText = 'Send \u27a4';",
                timeout=2.0,
            )
            await scroll_to_bottom()

    # Event wiring
    ui.on("load_guidelines_click", on_load_guidelines)
    ui.on("clear_chat_click",      on_clear_chat)
    ui.on("send_message_click",    on_send_message)

    ui.add_body_html('''
    <script>
    setTimeout(function() {
        var loadBtn  = document.getElementById('load-btn');
        var clearBtn = document.getElementById('clear-btn');
        var sendBtn  = document.getElementById('send-btn');
        if (loadBtn)  loadBtn.addEventListener('click',  function() { emitEvent('load_guidelines_click', {}); });
        if (clearBtn) clearBtn.addEventListener('click', function() { emitEvent('clear_chat_click', {}); });
        if (sendBtn)  sendBtn.addEventListener('click',  function() { emitEvent('send_message_click', {}); });
        document.addEventListener('keydown', function(e) {
            var active   = document.activeElement;
            var inputBar = document.querySelector('.input-bar');
            if (!active || !inputBar || !inputBar.contains(active)) return;
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                emitEvent('send_message_click', {});
            }
        });
    }, 700);
    </script>
    ''')


# ---------------------------------------------------------------------------
# 5.  Entry point
# ---------------------------------------------------------------------------

if __name__ in {"__main__", "__mp_main__"}:
    ui.run(
        title="University Admissions Bot",
        port=8080,
        host="0.0.0.0",
        favicon="\U0001f393",
        reload=False,
        show=False,
        dark=True,
    )