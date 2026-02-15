import streamlit as st
from streamlit_option_menu import option_menu
from typing import Dict, Optional, Any
import time

# --- CONFIGURATION ---
PAGE_CONFIG: Dict[str, Any] = {
    "page_title": "Uchiha Legacy",
    "page_icon": "🍥",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# --- STYLES ---
def load_css() -> None:
    """Loads custom CSS styles for the application."""
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;900&display=swap');
        
        /* Global Styles */
        .stApp {
            background: linear-gradient(135deg, #0a0000 0%, #1a0505 50%, #0a0000 100%);
        }
        
        /* Typography */
        .main-title {
            font-family: 'Poppins', sans-serif;
            font-size: 5rem;
            font-weight: 700;
            text-align: center;
            color: #ff5722;
            text-shadow: 0 0 20px rgba(255, 100, 0, 0.6);
            margin: 2rem 0;
        }
        
        .entrance-title {
            font-family: 'Poppins', sans-serif;
            font-size: 6rem;
            font-weight: 900;
            color: #ff5722;
            text-shadow: 0 0 40px rgba(255, 100, 0, 0.9);
            text-align: center;
            margin: 0;
            letter-spacing: 0.5rem;
            animation: glow 2s ease-in-out infinite;
        }
        
        @keyframes glow {
            0%, 100% { text-shadow: 0 0 40px rgba(255, 100, 0, 0.9); }
            50% { text-shadow: 0 0 60px rgba(255, 100, 0, 1), 0 0 80px rgba(255, 100, 0, 0.8); }
        }
        
        .subtitle, .entrance-subtitle {
            font-family: 'Poppins', sans-serif;
            color: white;
            text-align: center;
            text-shadow: 0 0 10px rgba(255, 100, 0, 0.7);
        }
        
        .subtitle { font-size: 1.8rem; font-weight: 600; margin-bottom: 2rem; }
        .entrance-subtitle { font-size: 1.5rem; margin-top: 1rem; margin-bottom: 2rem; }
        
        .instruction {
            color: rgba(255, 255, 255, 0.8);
            text-align: center;
            font-size: 1.2rem;
            margin-top: 2rem;
            animation: pulse 2s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 0.6; }
            50% { opacity: 1; }
        }
        
        .neon-text {
            color: #fff;
            font-size: 1.8rem;
            font-weight: 700;
            font-family: 'Poppins', sans-serif;
            text-shadow: 0 0 10px rgba(255, 100, 0, 0.5);
        }
        
        /* Components */
        .custom-card {
            background: rgba(20, 0, 0, 0.9);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            padding: 2.5rem;
            border: 2px solid rgba(255, 100, 0, 0.5);
            box-shadow: 0 15px 40px rgba(255, 80, 0, 0.3);
            margin: 1.5rem 0;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .custom-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 20px 50px rgba(255, 80, 0, 0.5);
        }
        
        /* Inputs & Buttons */
        .stTextInput > div > div > input {
            background: rgba(30, 0, 0, 0.9) !important;
            border: 3px solid #ff6f00 !important;
            border-radius: 25px !important;
            color: white !important;
            padding: 2rem !important;
            font-size: 1.4rem !important;
            font-family: 'Poppins', sans-serif !important;
            height: 70px !important;
        }
        
        .stTextInput > div > div > input::placeholder { color: rgba(255, 255, 255, 0.5) !important; }
        .stTextInput > label { color: white !important; font-size: 1.3rem !important; font-weight: 600 !important; }
        
        .stButton > button {
            background: linear-gradient(135deg, #d84315, #ff5722, #ff7043) !important;
            color: white !important;
            border: 2px solid #ff6f00 !important;
            border-radius: 40px !important;
            padding: 1.2rem 3rem !important;
            font-weight: 700 !important;
            font-size: 1.2rem !important;
            text-transform: uppercase !important;
            letter-spacing: 2px !important;
            font-family: 'Poppins', sans-serif !important;
            box-shadow: 0 8px 30px rgba(255, 100, 0, 0.5) !important;
            transition: all 0.3s ease !important;
        }
        
        .stButton > button:hover {
            transform: translateY(-3px) !important;
            box-shadow: 0 12px 40px rgba(255, 120, 0, 0.7) !important;
        }
        
        .stButton > button:active {
            transform: scale(0.95) !important;
        }
        
        /* Sidebar & Metrics */
        section[data-testid="stSidebar"] {
            background: rgba(15, 0, 0, 0.95);
            border-right: 3px solid rgba(255, 100, 0, 0.4);
        }
        
        [data-testid="stMetricValue"] {
            font-size: 3rem !important;
            font-weight: 700 !important;
            color: #ff5722 !important;
        }
        
        [data-testid="stMetricLabel"] { font-size: 1.1rem !important; color: white !important; }
        
        .stProgress > div > div > div {
            background: linear-gradient(90deg, #d84315, #ff5722, #ff7043);
            height: 12px !important;
            border-radius: 12px;
        }
        
        img {
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(255, 80, 0, 0.4);
            border: 3px solid rgba(255, 80, 0, 0.4);
        }
        
        /* Power Effect Overlay */
        @keyframes power-flash {
            0% { opacity: 0; }
            50% { opacity: 1; }
            100% { opacity: 0; }
        }
        
        .power-effect {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 9999;
            animation: power-flash 1s ease-out;
        }
        
        .sharingan-effect {
            background: radial-gradient(circle, rgba(255, 0, 0, 0.6) 0%, transparent 70%);
        }
        
        .jutsu-effect {
            background: radial-gradient(circle, rgba(0, 100, 255, 0.6) 0%, transparent 70%);
        }
        
        /* Hide Streamlit Elements */
        #MainMenu, footer, header { visibility: hidden; }
        </style>
    """, unsafe_allow_html=True)

def load_entrance_css() -> None:
    """Loads specific CSS for the entrance page overlay."""
    st.markdown("""
        <style>
        .stApp {
            background-image: url('https://i.ytimg.com/vi/lTuDRcvYfNQ/maxresdefault.jpg');
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }
        .stApp::before {
            content: "";
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);
            z-index: -1;
        }
        
        /* Centered entrance container */
        .entrance-container {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            min-height: 80vh;
            padding: 2rem;
        }
        
        /* Entrance button styling */
        .entrance-btn-container .stButton > button {
            border-radius: 50px !important;
            padding: 2rem 4rem !important;
            font-size: 1.8rem !important;
            letter-spacing: 4px !important;
            box-shadow: 0 15px 50px rgba(255, 100, 0, 0.8) !important;
            width: 100% !important;
            min-width: 400px !important;
        }
        
        .entrance-btn-container .stButton > button:hover {
            transform: translateY(-5px) scale(1.05) !important;
            box-shadow: 0 20px 60px rgba(255, 120, 0, 1) !important;
        }
        </style>
    """, unsafe_allow_html=True)

# --- AUTHENTICATION ---
class Authenticator:
    USERS = {
        'sasuke': {'password': 'sharingan', 'name': 'Sasuke Uchiha', 'email': 'sasuke@uchiha.com'},
        'itachi': {'password': 'mangekyou', 'name': 'Itachi Uchiha', 'email': 'itachi@uchiha.com'},
        'madara': {'password': 'rinnegan', 'name': 'Madara Uchiha', 'email': 'madara@uchiha.com'}
    }

    @classmethod
    def login(cls, username, password) -> bool:
        if username in cls.USERS and cls.USERS[username]['password'] == password:
            st.session_state.authenticated = True
            st.session_state.name = cls.USERS[username]['name']
            st.session_state.username = username
            return True
        return False

    @staticmethod
    def logout() -> None:
        st.session_state.authenticated = False
        st.session_state.name = None
        st.session_state.username = None

# --- APP LOGIC ---
def init_session_state() -> None:
    defaults = {
        'music_started': False,
        'show_entrance': True,
        'authenticated': False,
        'name': None,
        'username': None,
        'show_power_effect': False,
        'power_effect_type': None,
        'power_message': None
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def show_power_effect(effect_type: str, message: str) -> None:
    """Display a visual power effect"""
    effect_class = "sharingan-effect" if effect_type == "sharingan" else "jutsu-effect"
    st.markdown(f'<div class="power-effect {effect_class}"></div>', unsafe_allow_html=True)
    
    # Display message with animation
    st.markdown(f"""
        <div style="
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            z-index: 10000;
            background: rgba(0, 0, 0, 0.9);
            border: 3px solid #ff5722;
            border-radius: 20px;
            padding: 3rem 4rem;
            box-shadow: 0 0 50px rgba(255, 100, 0, 0.8);
            animation: power-flash 1s ease-out;
        ">
            <h2 style="
                color: #ff5722;
                font-size: 3rem;
                font-weight: 900;
                text-align: center;
                margin: 0;
                text-shadow: 0 0 20px rgba(255, 100, 0, 1);
            ">{message}</h2>
        </div>
    """, unsafe_allow_html=True)

def play_audio(url: str, volume: float = 0.25, autoplay: bool = True, loop: bool = False) -> None:
    loop_attr = "loop" if loop else ""
    autoplay_attr = "autoplay" if autoplay else ""
    audio_id = f"audio_{hash(url) % 10000}"
    st.markdown(f"""
        <audio {autoplay_attr} {loop_attr} id="{audio_id}">
            <source src="{url}" type="audio/mpeg">
        </audio>
        <script>
            var audio = document.getElementById('{audio_id}');
            if(audio) {{ audio.volume = {volume}; }}
        </script>
    """, unsafe_allow_html=True)

# --- PAGES ---
def show_entrance_page():
    load_entrance_css()
    
    # Centered container
    st.markdown('<div class="entrance-container">', unsafe_allow_html=True)
    st.markdown('<div class="entrance-title">🔥 UCHIHA LEGACY 🔥</div>', unsafe_allow_html=True)
    st.markdown('<div class="entrance-subtitle">Préparez-vous à entrer dans le monde des ninjas</div>', unsafe_allow_html=True)
    
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    
    # Button container with custom class
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="entrance-btn-container">', unsafe_allow_html=True)
        if st.button("🎵 ENTRER ET LANCER LA MUSIQUE 🎵", key="entrance_btn"):
            st.session_state.show_entrance = False
            st.session_state.music_started = True
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="instruction">⚡ Cliquez sur le bouton ou appuyez sur ENTRÉE ⚡</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Entrance specific JS for Enter key
    st.components.v1.html("""
        <script>
        document.addEventListener('keydown', function(event) {
            if (event.key === 'Enter') {
                const buttons = window.parent.document.querySelectorAll('.stButton button');
                if (buttons.length > 0) buttons[0].click();
            }
        });
        </script>
    """, height=0)

def show_login_page():
    st.markdown('<h1 class="main-title">🔥 UCHIHA LEGACY 🔥</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Bienvenue dans le Monde des Ninjas</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([0.5, 4, 0.5])
    with col2:
        st.markdown('<div class="custom-card" style="padding: 3rem 4rem;">', unsafe_allow_html=True)
        st.markdown('<h2 class="neon-text" style="text-align: center; margin-bottom: 2rem; font-size: 2.2rem;">🔐 CONNEXION</h2>', unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("👤 Username", placeholder="Entrez votre username")
            password = st.text_input("🔑 Password", type="password", placeholder="Entrez votre mot de passe")
            
            st.markdown("<br>", unsafe_allow_html=True)
            submit = st.form_submit_button("🔥 SE CONNECTER 🔥")
            
            if submit:
                if username and password:
                    if Authenticator.login(username, password):
                        st.success(f"✅ Bienvenue {Authenticator.USERS[username]['name']} !")
                        st.balloons()
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("❌ Username ou mot de passe incorrect !")
                else:
                    st.warning("⚠️ Veuillez remplir tous les champs")
        
        st.markdown("""
        <div style="background: rgba(255, 80, 0, 0.12); padding: 2rem; border-radius: 15px; border: 2px solid rgba(255, 100, 0, 0.4); margin-top: 2rem;">
            <h3 style="color: #ff5722; text-align: center; font-size: 1.6rem; margin-bottom: 1.2rem; font-weight: 700;">🎯 IDENTIFIANTS DE TEST</h3>
            <p style="color: white; font-size: 1.2rem; line-height: 2.5; font-weight: 600;">
            👤 Username: <span style="color: #ff7043;">sasuke</span> | Password: <span style="color: #ff7043;">sharingan</span><br>
            👤 Username: <span style="color: #ff7043;">itachi</span> | Password: <span style="color: #ff7043;">mangekyou</span><br>
            👤 Username: <span style="color: #ff7043;">madara</span> | Password: <span style="color: #ff7043;">rinnegan</span>
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

def page_home():
    st.markdown('<h1 class="main-title">🔥 UCHIHA LEGACY 🔥</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Le Pouvoir Ultime du Clan Uchiha</p>', unsafe_allow_html=True)
    
    # Metrics
    metrics = [
        ("🔥 Missions", "1,247", "+23"),
        ("⚡ Niveau", "S-Rank", "+1"),
        ("🎯 Jutsu", "156", "+7"),
        ("👁️ Chakra", "95%", "+5%")
    ]
    cols = st.columns(4)
    for col, (label, value, delta) in zip(cols, metrics):
        with col:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.metric(label, value, delta)
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    c1, c2 = st.columns([1, 1])
    with c1:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.markdown('<h2 class="neon-text">📜 Citation Légendaire</h2>', unsafe_allow_html=True)
        st.markdown("""
        <div style="padding: 1.5rem;">
            <p style="color: white; font-style: italic; font-size: 1.2rem; line-height: 1.8;">
            "Ceux qui ne respectent pas les règles sont des moins que rien, 
            mais ceux qui abandonnent leurs compagnons sont encore pire."
            </p>
            <p style="color: #ff5722; font-weight: bold; text-align: right; margin-top: 1.5rem; font-size: 1.1rem;">
            — Obito Uchiha
            </p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🔥 ACTIVER LE SHARINGAN", use_container_width=True, key="sharingan_btn"):
            show_power_effect("sharingan", "👁️ SHARINGAN ACTIVÉ! 👁️")
            play_audio("https://www.myinstants.com/media/sounds/sharingan-sound-effect.mp3", volume=0.3, autoplay=True)
            st.balloons()
            time.sleep(2)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with c2:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.markdown('<h2 class="neon-text">👁️ Madara Uchiha</h2>', unsafe_allow_html=True)
        st.image("https://www.japanfm.fr/wp-content/uploads/2023/04/madara-uchiha-rinnegan-naruto-shippuden.png", use_container_width=True)
        if st.button("⚡ LANCER JUTSU", use_container_width=True, key="jutsu_main"):
            show_power_effect("jutsu", "⚡ RINNEGAN ACTIVÉ! ⚡")
            play_audio("https://www.myinstants.com/media/sounds/madara-uchiha-almighty-push.mp3", volume=0.3, autoplay=True)
            st.snow()
            time.sleep(2)
        st.markdown('</div>', unsafe_allow_html=True)

def page_gallery():
    st.markdown('<h1 class="main-title">📸 GALERIE</h1>', unsafe_allow_html=True)
    
    summons = [
        ("🐱 Neko no Jutsu", "https://static.streamlit.io/examples/cat.jpg", "C", 0.2, "cat"),
        ("🐕 Inu no Jutsu", "https://static.streamlit.io/examples/dog.jpg", "B", 0.45, "dog"),
        ("🦉 Fukurō no Jutsu", "https://static.streamlit.io/examples/owl.jpg", "A", 0.7, "owl")
    ]
    
    cols = st.columns(3)
    for col, (name, img, rank, prog, key) in zip(cols, summons):
        with col:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.markdown(f'<h3 style="color: white; font-size: 1.4rem;">{name}</h3>', unsafe_allow_html=True)
            st.image(img, use_container_width=True)
            st.markdown(f'<p style="color: #ff5722; font-size: 1.1rem;">Rang: {rank}</p>', unsafe_allow_html=True)
            st.progress(prog)
            if st.button("🔥 INVOQUER", key=key, use_container_width=True):
                st.success(f"✅ {name} invoqué avec succès!")
                st.balloons()
            st.markdown('</div>', unsafe_allow_html=True)

def page_jutsu():
    st.markdown('<h1 class="main-title">⚡ ARSENAL JUTSU</h1>', unsafe_allow_html=True)
    
    jutsus = [
        {"name": "🔥 Katon: Gōkakyū", "level": 95, "chakra": 40, "desc": "Boule de feu géante"},
        {"name": "⚡ Chidori", "level": 92, "chakra": 65, "desc": "Mille oiseaux"},
        {"name": "👁️ Sharingan", "level": 100, "chakra": 30, "desc": "Œil copieur"},
        {"name": "🌀 Amaterasu", "level": 98, "chakra": 80, "desc": "Flammes noires"}
    ]
    
    col1, col2 = st.columns(2)
    for idx, jutsu in enumerate(jutsus):
        with col1 if idx % 2 == 0 else col2:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.markdown(f'<h3 style="color: white; font-size: 1.6rem;">{jutsu["name"]}</h3>', unsafe_allow_html=True)
            st.markdown(f'<p style="color: rgba(255, 255, 255, 0.7); font-size: 1rem; margin-bottom: 1rem;">{jutsu["desc"]}</p>', unsafe_allow_html=True)
            st.markdown('<p style="color: white; font-size: 1.1rem;">Maîtrise</p>', unsafe_allow_html=True)
            st.progress(jutsu['level'] / 100)
            st.markdown('<p style="color: white; font-size: 1.1rem;">Chakra</p>', unsafe_allow_html=True)
            st.progress(jutsu['chakra'] / 100)
            if st.button(f"⚡ UTILISER", key=f"j_{idx}", use_container_width=True):
                show_power_effect("jutsu", f"⚡ {jutsu['name']} ACTIVÉ! ⚡")
                play_audio("https://www.myinstants.com/media/sounds/madara-uchiha-almighty-push.mp3", volume=0.3, autoplay=True)
                st.success(f"✅ {jutsu['name']} utilisé avec succès!")
                st.balloons()
                time.sleep(1)
            st.markdown('</div>', unsafe_allow_html=True)

def page_stats():
    st.markdown('<h1 class="main-title">📊 STATISTIQUES</h1>', unsafe_allow_html=True)
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="neon-text">🎯 ATTRIBUTS NINJA</h2>', unsafe_allow_html=True)
    
    stats = [("💪 Force", 95), ("⚡ Vitesse", 92), ("🧠 Intelligence", 98), ("🎯 Précision", 97), ("🔥 Chakra", 96)]
    cols = st.columns(5)
    for col, (attr, val) in zip(cols, stats):
        with col:
            st.metric(attr, f"{val}/100")
            st.progress(val / 100)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Additional stats section
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="neon-text">🏆 Réalisations</h3>', unsafe_allow_html=True)
        achievements = [
            "🥇 100 Missions S-Rank",
            "⚔️ Maître Jutsu",
            "👁️ Sharingan Parfait",
            "🔥 Légende Uchiha"
        ]
        for achievement in achievements:
            st.markdown(f'<p style="color: white; font-size: 1.2rem; margin: 0.8rem 0;">✓ {achievement}</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="neon-text">📈 Progression</h3>', unsafe_allow_html=True)
        st.markdown('<p style="color: white; font-size: 1.1rem;">Niveau actuel</p>', unsafe_allow_html=True)
        st.progress(0.85)
        st.markdown('<p style="color: #ff5722; font-size: 1rem;">85% vers le niveau suivant</p>', unsafe_allow_html=True)
        st.markdown('<p style="color: white; font-size: 1.1rem; margin-top: 1.5rem;">Expérience totale</p>', unsafe_allow_html=True)
        st.metric("XP", "156,789", "+2,450")
        st.markdown('</div>', unsafe_allow_html=True)

def sidebar():
    with st.sidebar:
        st.markdown(f'<h2 class="neon-text" style="text-align: center;">🍥 {st.session_state.name}</h2>', unsafe_allow_html=True)
        st.markdown('<p style="color: white; text-align: center; font-size: 1.2rem; font-weight: 600;">⚡ S-RANK NINJA ⚡</p>', unsafe_allow_html=True)
        st.markdown("---")
        
        selection = option_menu(
            menu_title="⚔️ NAVIGATION",
            options=["🏠 Accueil", "📸 Galerie", "⚡ Jutsu", "📊 Stats"],
            icons=['house-fill', 'images', 'lightning-fill', 'bar-chart-fill'],
            menu_icon="fire",
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "transparent"},
                "icon": {"color": "#ff5722", "font-size": "1.2rem"},
                "nav-link": {
                    "font-size": "1.1rem",
                    "text-align": "left",
                    "margin": "0.5rem 0",
                    "padding": "0.8rem 1rem",
                    "border-radius": "10px",
                    "color": "white",
                    "background-color": "rgba(255, 87, 34, 0.1)"
                },
                "nav-link-selected": {
                    "background": "linear-gradient(90deg, #d84315, #ff5722)",
                    "font-weight": "600"
                },
            }
        )
        
        st.markdown("---")
        if st.button("🚪 DÉCONNEXION", use_container_width=True):
            Authenticator.logout()
            st.rerun()
    return selection

# --- MAIN ---
def main():
    st.set_page_config(**PAGE_CONFIG)
    init_session_state()
    
    # CSS Loading
    load_css()
    
    # Background Music
    if st.session_state.music_started and not st.session_state.show_entrance:
        play_audio("https://www.bensound.com/bensound-music/bensound-epic.mp3", volume=0.15, autoplay=True, loop=True)

    # Routing
    if st.session_state.show_entrance:
        show_entrance_page()
    elif not st.session_state.authenticated:
        show_login_page()
    else:
        selection = sidebar()
        if selection == "🏠 Accueil":
            page_home()
        elif selection == "📸 Galerie":
            page_gallery()
        elif selection == "⚡ Jutsu":
            page_jutsu()
        elif selection == "📊 Stats":
            page_stats()

if __name__ == "__main__":
    main()
    selected = option_menu(
    menu_title="Navigation",
    options=["Accueil", "Profil", "Contact"],
    icons=["house", "person", "envelope"],
    menu_icon="cast",
    default_index=0
)