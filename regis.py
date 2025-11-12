import streamlit as st
import sqlite3
import hashlib

# ==============================
# Konfigurasi halaman
# ==============================
st.set_page_config(
    page_title="NutriPick | Register",
    page_icon="🥗",
    layout="centered"
)

# ==============================
# Fungsi bantu
# ==============================
def make_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_user_table():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY, password TEXT)''')
    conn.commit()
    conn.close()

def add_user(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False

# ==============================
# Tampilan register
# ==============================
st.markdown("""
    <div style='text-align:center'>
        <h1 style='color:#4CAF50;'>🥗 NutriPick</h1>
        <h3 style='color:#555;'>Daftar Akun Baru</h3>
    </div>
    <hr>
""", unsafe_allow_html=True)

create_user_table()

st.subheader("📝 Form Registrasi")

username = st.text_input("Buat Username", placeholder="Masukkan username baru")
password = st.text_input("Buat Password", type="password", placeholder="Masukkan password")
confirm = st.text_input("Konfirmasi Password", type="password", placeholder="Ulangi password")

if st.button("Daftar", use_container_width=True):
    if not username or not password:
        st.warning("⚠️ Harap isi semua kolom.")
    elif password != confirm:
        st.error("❌ Password tidak cocok.")
    else:
        hashed_pw = make_hash(password)
        if add_user(username, hashed_pw):
            st.success("✅ Akun berhasil dibuat! Silakan login.")
            st.info("Klik tombol di bawah untuk kembali ke halaman login.")
            if st.button("Kembali ke Login"):
                st.switch_page("login")
        else:
            st.error("❌ Username sudah terdaftar, silakan gunakan nama lain.")

# ==============================
# Footer
# ==============================
st.markdown("""
    <hr>
    <p style='text-align:center; color:gray; font-size:13px;'>
        © 2025 NutriPick | Universitas Kristen Duta Wacana
    </p>
""", unsafe_allow_html=True)
