import streamlit as st
import random
import time
from datetime import datetime

# --- 1. PAGE SETUP ---
st.set_page_config(
    page_title="Cinema Queue Live", 
    page_icon="🍿", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- 2. VIBRANT "LIFE" CSS (UPDATED BUTTONS) ---
st.markdown("""
<style>
    /* IMPORT FONT: Nunito (Round and Friendly) */
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Nunito', sans-serif;
    }

    /* --- THE VIBRANT BACKGROUND --- */
    .stApp {
        background: #FF416C; 
        background: -webkit-linear-gradient(to right, #FF4B2B, #FF416C); 
        background: linear-gradient(to right, #8A2387, #E94057, #F27121);
    }

    /* Hide Streamlit junk */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display:none;}

    /* --- TITLES --- */
    .title-box {
        background: rgba(255, 255, 255, 0.9);
        padding: 20px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }
    .main-title {
        font-size: 3rem;
        font-weight: 900;
        color: #E94057; 
        text-transform: uppercase;
        letter-spacing: 2px;
        margin: 0;
    }
    .sub-title {
        font-size: 1.2rem;
        color: #555;
        font-weight: 700;
    }

    /* --- CONTROL PANEL --- */
    .control-panel {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 25px;
        border-radius: 20px;
        color: white;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
    }
    .control-header {
        font-size: 1.5rem;
        font-weight: 900;
        margin-bottom: 15px;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }

    /* --- NEW BUTTON DESIGNS (THE FIX) --- */
    
    /* 1. Base Button Style (Applies to Add & Reset) */
    .stButton > button {
        background-image: linear-gradient(to right, #4facfe 0%, #00f2fe 100%); /* Electric Blue */
        color: white;
        border: none;
        border-radius: 50px; /* Pill Shape */
        height: 60px; /* Bigger */
        font-size: 18px;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 1px;
        box-shadow: 0 10px 20px rgba(0, 242, 254, 0.5); /* Glowing Shadow */
        transition: all 0.3s ease-in-out;
        cursor: pointer;
        width: 100%;
    }

    /* 2. Hover Effect (Float Up) */
    .stButton > button:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 25px rgba(0, 242, 254, 0.6);
    }

    /* 3. Click Effect (Press Down) */
    .stButton > button:active {
        transform: translateY(2px);
        box-shadow: 0 5px 10px rgba(0, 0, 0, 0.2);
    }

    /* 4. PRIMARY Button (Serve Next) - Overrides the base style */
    /* This targets the Serve button specifically because it uses type='primary' */
    button[kind="primary"] {
        background-image: linear-gradient(to right, #f83600 0%, #f9d423 100%); /* Orange-Gold Fire */
        box-shadow: 0 10px 20px rgba(248, 54, 0, 0.5);
    }
    button[kind="primary"]:hover {
        box-shadow: 0 15px 25px rgba(248, 54, 0, 0.7);
    }
    button[kind="primary"]:focus {
        color: white; /* Fixes text color on click */
    }

    /* --- QUEUE TICKET CARDS (Unchanged) --- */
    @keyframes pulse-animation {
        0% { transform: scale(1); box-shadow: 0 0 0 0 rgba(255, 255, 255, 0.7); }
        70% { transform: scale(1.02); box-shadow: 0 0 0 10px rgba(255, 255, 255, 0); }
        100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(255, 255, 255, 0); }
    }

    .ticket-card {
        background: white;
        color: #333;
        border-radius: 15px;
        padding: 15px 20px;
        margin-bottom: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        border-left: 10px solid #ddd;
        transition: all 0.3s ease;
    }
    .ticket-first {
        border-left: 10px solid #00C853; 
        background: #F1F8E9;
        animation: pulse-animation 2s infinite;
        border: 2px solid #00C853;
    }
    .t-avatar { font-size: 2.5rem; margin-right: 15px; }
    .t-info { flex-grow: 1; }
    .t-id { font-size: 1.4rem; font-weight: 900; color: #333; }
    .t-name { font-size: 1.1rem; color: #666; font-weight: 700; }
    .t-time { font-size: 0.8rem; color: #aaa; font-weight: 600; text-transform: uppercase; }

    /* --- HISTORY LIST (Unchanged) --- */
    .history-card {
        background: rgba(255, 255, 255, 0.8);
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 5px;
        font-size: 0.9rem;
        color: #444;
        border-left: 5px solid #8A2387;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. LOGIC (Unchanged) ---
if 'queue' not in st.session_state: st.session_state.queue = []
if 'history' not in st.session_state: st.session_state.history = []
if 'ticket_id' not in st.session_state: st.session_state.ticket_id = 501

def get_avatar(name):
    avatars = ["🦄", "🦁", "🐼", "🐨", "🐸", "🐷", "🐯", "🐙", "🐵", "🦊", "🐻", "🐰"]
    return random.choice(avatars)

def enqueue():
    names = ["Sophia", "Jackson", "Olivia", "Liam", "Emma", "Noah", "Ava", "Lucas", "Isabella", "Mason"]
    name = random.choice(names)
    new_ticket = {
        "id": st.session_state.ticket_id,
        "name": name,
        "avatar": get_avatar(name),
        "time": datetime.now().strftime("%I:%M %p")
    }
    st.session_state.queue.append(new_ticket)
    st.session_state.ticket_id += 1

def dequeue():
    if st.session_state.queue:
        person = st.session_state.queue.pop(0)
        person['out_time'] = datetime.now().strftime("%I:%M %p")
        st.session_state.history.insert(0, person)
        if len(st.session_state.history) % 3 == 0:
            st.balloons()
    else:
        st.warning("⚠️ No one to serve!")

def reset():
    st.session_state.queue = []
    st.session_state.history = []
    st.session_state.ticket_id = 501

# --- 4. LAYOUT (Unchanged) ---

# Header Section
st.markdown("""
<div class="title-box">
    <div class="main-title">🍿 POPCORN TICKETS</div>
    <div class="sub-title">Live Queue Simulator</div>
</div>
""", unsafe_allow_html=True)

# 3-Column Layout
col1, col2, col3 = st.columns([1, 2, 1], gap="medium")

# --- LEFT: CONTROLS ---
with col1:
    st.markdown('<div class="control-panel">', unsafe_allow_html=True)
    st.markdown('<div class="control-header">🕹️ Actions</div>', unsafe_allow_html=True)
    
    if st.button("➕ Add Customer", type="secondary"):
        enqueue()
    
    st.write("") # Spacer
    
    # Primary button (Styled Orange/Gold via CSS)
    if st.button("🎟️ Serve Next", type="primary"):
        dequeue()
    
    st.markdown("---")
    
    if st.button("🔄 Start Over"):
        reset()
        
    # Waiting Count
    count = len(st.session_state.queue)
    st.markdown(f"""
    <div style="text-align:center; margin-top:20px;">
        <span style="font-size:3rem; font-weight:900;">{count}</span>
        <br>WAITING
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- CENTER: THE QUEUE ---
with col2:
    if not st.session_state.queue:
        # Empty State
        st.markdown("""
        <div style="background: rgba(255,255,255,0.5); padding: 40px; border-radius: 20px; text-align: center;">
            <div style="font-size: 4rem;">✨</div>
            <h2 style="color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,0.2);">Line is Empty!</h2>
            <p style="color: #eee;">Click "Add Customer" to start the show.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Render the List
        for index, ticket in enumerate(st.session_state.queue):
            css_class = "ticket-card ticket-first" if index == 0 else "ticket-card"
            status = "SERVING NOW" if index == 0 else f"WAITING IN SPOT #{index+1}"
            
            st.markdown(f"""
            <div class="{css_class}">
                <div style="display:flex; align-items:center;">
                    <div class="t-avatar">{ticket['avatar']}</div>
                    <div class="t-info">
                        <div class="t-id">#{ticket['id']} <span style="font-weight:400; font-size:0.9rem; color:#aaa;"> // {ticket['name']}</span></div>
                        <div class="t-time">{status} • {ticket['time']}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# --- RIGHT: HISTORY ---
with col3:
    st.markdown('<div class="control-panel">', unsafe_allow_html=True)
    st.markdown('<div class="control-header">✅ Served</div>', unsafe_allow_html=True)
    
    if not st.session_state.history:
        st.caption("History is empty.")
    
    for item in st.session_state.history[:6]: # Show last 6
        st.markdown(f"""
        <div class="history-card">
            <div style="font-weight:bold;">#{item['id']} {item['name']} {item['avatar']}</div>
            <div style="font-size:0.75rem; color:#888;">Served: {item['out_time']}</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown('</div>', unsafe_allow_html=True)