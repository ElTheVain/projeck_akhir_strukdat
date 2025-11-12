# import streamlit as st

# # ==============================
# # KONFIGURASI DASAR
# # ==============================
# st.set_page_config(
#     page_title="NutriPick | Dashboard",
#     page_icon="🥗",
#     layout="wide"
# )

# # ==============================
# # CEK LOGIN
# # ==============================
# if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
#     st.warning("⚠️ Anda belum login. Silakan login terlebih dahulu.")
#     st.switch_page("login")

# # ==============================
# # SIDEBAR NAVIGASI
# # ==============================
# st.sidebar.title("🌿 Navigasi")
# if st.sidebar.button("🚪 Logout"):
#     st.session_state.clear()
#     st.experimental_rerun()

# # ==============================
# # KONTEN UTAMA
# # ==============================
# st.markdown(f"""
#     <div style='padding:20px;'>
#         <h1 style='color:#4CAF50;'>Selamat Datang, {st.session_state["username"]}! 👋</h1>
#         <h3 style='margin-top:-10px;'>di Aplikasi <b>NutriPick</b> 🥗</h3>
#         <hr>
#         <p style='font-size:16px; text-align:justify;'>
#             <b>NutriPick</b> adalah aplikasi berbasis <i>Artificial Intelligence</i> yang membantu Anda menemukan
#             rekomendasi menu sehat berdasarkan bahan makanan yang tersedia dan kebutuhan kalori Anda.
#             Aplikasi ini mengintegrasikan model AI seperti <b>Gemini</b>, <b>ChatGPT</b>, dan <b>Qwen AI</b>
#             untuk memberikan saran menu terbaik dan edukatif.
#         </p>
#     </div>
# """, unsafe_allow_html=True)

# # ==============================
# # INFORMASI & PANDUAN
# # ==============================
# st.info("""
# ### Panduan Penggunaan:
# 1. Gunakan menu rekomendasi untuk mencari menu sehat berdasarkan bahan dan batas kalori Anda.
# 2. Lihat visualisasi data untuk memahami hubungan antara bahan dan menu.
# 3. Klik tombol **Logout** di sidebar untuk keluar dari aplikasi.
# """)

# # ==============================
# # FOOTER
# # ==============================
# st.markdown("""
#     <hr>
#     <p style='text-align:center; color:gray; font-size:13px;'>
#         © 2025 NutriPick | Dibuat dengan ❤️ menggunakan Streamlit
#     </p>
# """, unsafe_allow_html=True)
