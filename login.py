
import streamlit as st
from streamlit_oauthlib import OAuth2Component
import requests

# ========================================
# KONFIGURASI GOOGLE OAUTH
# ========================================
GOOGLE_CLIENT_ID = "MASUKKAN_CLIENT_ID_KAMU_DI_SINI"
GOOGLE_CLIENT_SECRET = "MASUKKAN_CLIENT_SECRET_KAMU_DI_SINI"
REDIRECT_URI = "http://localhost:8501"

AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
REVOKE_URL = "https://oauth2.googleapis.com/revoke"

# Inisialisasi komponen OAuth
oauth2 = OAuth2Component(
    GOOGLE_CLIENT_ID,
    GOOGLE_CLIENT_SECRET,
    AUTHORIZE_URL,
    TOKEN_URL,
    TOKEN_URL,
    REVOKE_URL
)

st.set_page_config(page_title="NutriPick | Login", page_icon="🥗", layout="centered")

# ========================================
# TAMPILAN LOGIN PAGE
# ========================================
st.markdown("""
    <div style='text-align: center;'>
        <h1 style='color: #4CAF50;'>🥗 NutriPick</h1>
        <h3 style='color: #555;'>Sistem Rekomendasi Menu Sehat<br>Berbasis Multi-AI</h3>
    </div>
    <hr>
""", unsafe_allow_html=True)

st.subheader("🔐 Masuk dengan Akun Google")

# ========================================
# LOGIN MENGGUNAKAN GOOGLE
# ========================================
if "token" not in st.session_state:
    result = oauth2.authorize_button(
        name="Login dengan Google",
        icon="🔑",
        redirect_uri=REDIRECT_URI,
        scope=["openid", "email", "profile"],
        key="google-login",
    )

    if result:
        st.session_state["token"] = result
        st.experimental_rerun()
else:
    # Ambil informasi profil user dari token
    token = st.session_state["token"]
    headers = {"Authorization": f"Bearer {token['access_token']}"}
    user_info = requests.get("https://www.googleapis.com/oauth2/v3/userinfo", headers=headers).json()

    st.success(f"✅ Login berhasil sebagai {user_info['email']}")
    st.session_state["username"] = user_info["email"]
    st.session_state["logged_in"] = True

    st.image(user_info["picture"], width=80)
    st.write(f"Nama: {user_info['name']}")
    st.write(f"Email: {user_info['email']}")

    if st.button("Lanjut ke Halaman Utama"):
        st.switch_page("app")


