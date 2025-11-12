import streamlit as st
from datetime import datetime

# ==============================
# Konfigurasi Dasar
# ==============================
st.set_page_config(
    page_title="NutriPick | Dashboard",
    page_icon="🥗",
    layout="wide"
)

# ==============================
# Header Utama
# ==============================
st.markdown("""
    <style>
        .title {
            text-align: center;
            color: #4CAF50;
            font-size: 50px;
            font-weight: bold;
        }
        .subtitle {
            text-align: center;
            color: #555;
            font-size: 22px;
            margin-top: -10px;
        }
        .section-title {
            color: #4CAF50;
            font-weight: bold;
            font-size: 22px;
            margin-top: 20px;
        }
        .footer {
            text-align: center;
            color: gray;
            font-size: 13px;
            margin-top: 50px;
        }
    </style>
    
    <div class="title">🥗 NutriPick</div>
    <div class="subtitle">Sistem Rekomendasi Menu Sehat Berdasarkan Bahan dan Kalori</div>
    <hr>
""", unsafe_allow_html=True)

# ==============================
# Bagian Deskripsi Aplikasi
# ==============================
st.markdown("""
<p style='font-size:17px; text-align:justify;'>
<b>NutriPick</b> adalah aplikasi berbasis <i>Artificial Intelligence</i> yang membantu pengguna dalam 
menentukan menu makanan sehat berdasarkan bahan yang tersedia dan batas kalori yang diinginkan. 
Aplikasi ini menggunakan pendekatan <b>multi-AI fusion</b> dengan mengombinasikan hasil analisis 
dari <b>Gemini (Google AI)</b>, <b>ChatGPT (OpenAI)</b>, dan <b>Qwen AI (Alibaba)</b> untuk memberikan rekomendasi menu 
yang lebih akurat, bervariasi, dan sesuai kebutuhan nutrisi pengguna.
</p>
""", unsafe_allow_html=True)

# ==============================
# Fitur Utama
# ==============================
st.markdown("<div class='section-title'>🌿 Fitur Utama Aplikasi</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/992/992703.png", width=90)
    st.markdown("### 🍽️ Rekomendasi Menu")
    st.write("Temukan menu sehat berdasarkan bahan makanan dan batas kalori yang Anda tentukan.")
with col2:
    st.image("https://cdn-icons-png.flaticon.com/512/3214/3214747.png", width=90)
    st.markdown("### 📊 Visualisasi Nutrisi")
    st.write("Lihat grafik dan visualisasi hubungan bahan dengan menu untuk memahami kandungan gizi.")
with col3:
    st.image("https://cdn-icons-png.flaticon.com/512/2422/2422612.png", width=90)
    st.markdown("### 🤖 AI Fusion")
    st.write("Gabungkan hasil dari 3 model AI untuk mendapatkan rekomendasi terbaik dan personal.")

# ==============================
# Statistik Singkat
# ==============================
st.markdown("<div class='section-title'>📈 Statistik Aplikasi</div>", unsafe_allow_html=True)
colA, colB, colC, colD = st.columns(4)
with colA:
    st.metric("Total Menu", "120+", "Update Mingguan")
with colB:
    st.metric("Jumlah Pengguna", "3.5K", "Naik 12%")
with colC:
    st.metric("Model AI Aktif", "3", "Gemini • GPT • Qwen")
with colD:
    st.metric("Data Nutrisi", "2500+", "Bahan & Kalori")

# ==============================
# Informasi Tambahan
# ==============================
st.markdown("<div class='section-title'>💡 Tentang Aplikasi</div>", unsafe_allow_html=True)
st.info("""
NutriPick dikembangkan sebagai proyek sistem rekomendasi makanan sehat 
yang memanfaatkan struktur data **Graph** untuk menghubungkan bahan makanan dengan menu,
serta mengintegrasikan teknologi **Artificial Intelligence** dalam proses rekomendasinya.

Aplikasi ini dirancang untuk:
- Membantu pengguna membuat keputusan makanan yang lebih sehat.
- Mengoptimalkan waktu pencarian resep berdasarkan bahan yang tersedia.
- Mempromosikan gaya hidup sehat dengan pendekatan teknologi cerdas.
""")

# ==============================
# Footer
# ==============================
st.markdown(f"""
    <div class="footer">
        <hr>
        <p>© {datetime.now().year} NutriPick | Dibuat dengan ❤️ menggunakan Streamlit</p>
    </div>
""", unsafe_allow_html=True)
