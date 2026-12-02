import streamlit as st

st.set_page_config(page_title="Nilai Akhir Calculator 💖", page_icon="💖", layout="centered")

KOMPONEN = [
    ("absen", "📍 Absen / Kehadiran", 10),
    ("tugas", "📝 Tugas", 20),
    ("uts", "✏️ UTS", 30),
    ("uas", "🔥 UAS", 40),
]
SKALA = [
    (85, "A", 4.00, "Slay banget! Kamu dewa/dewi kampus ✨"),
    (80, "A-", 3.70, "Hampir sempurna, auto bangga 💅"),
    (75, "B+", 3.30, "Keren! Dikit lagi nyentuh A 🌸"),
    (70, "B", 3.00, "Solid! Pertahankan ya 💪"),
    (65, "B-", 2.70, "Udah bagus, tinggal naikin dikit 🎀"),
    (60, "C+", 2.30, "Lumayan! Semangat terus 🍓"),
    (55, "C", 2.00, "Lulus, tapi ayo lebih gaspol 🚀"),
    (40, "D", 1.00, "Waduh... jangan nyerah, masih bisa remed 🥺"),
    (0, "E", 0.00, "Tenang, bangkit lagi semester depan 🫶"),
]

def cari_grade(n):
    for batas, huruf, ip, pesan in SKALA:
        if n >= batas:
            return huruf, ip, pesan

st.markdown("""
<style>
.stApp {background:#FFF0F6}
header[data-testid="stHeader"] {background:transparent}
.stApp label, .stApp p, .stApp [data-testid="stCaptionContainer"] {color:#4A1F35}
.stApp .hero h1 {color:#E0287A; font-weight:800; margin-bottom:0}
.stApp .hero p {color:#B07090; margin-top:0}
.stNumberInput input {border-radius:16px !important; font-weight:700; color:#4A1F35 !important; background:#FFFFFF !important}
.stNumberInput div[data-baseweb="input"] {border-radius:16px; border:2px solid #FF8FBF; background:#FFFFFF}
.stButton button {border-radius:999px; font-weight:700; border:2px solid #FF8FBF; background:#FFD6E8; color:#E0287A}
.stButton button[kind="primary"] {background:#FF4D94; border-color:#FF4D94; color:#FFFFFF}
.stButton button:hover {border-color:#E0287A; color:#E0287A}
.stButton button[kind="primary"]:hover {background:#E0287A; color:#FFFFFF}
.stProgress div[role="progressbar"] > div {background:#FF4D94}
.result {background:linear-gradient(135deg,#FF4D94,#FF8FBF); border-radius:28px;
         padding:28px; text-align:center; color:white; box-shadow:0 10px 30px #ff4d9455}
.result .circle {background:white; color:#E0287A; width:150px; height:150px; border-radius:50%;
         margin:10px auto; display:flex; align-items:center; justify-content:center;
         font-size:68px; font-weight:800}
.score {font-size:42px; font-weight:800; line-height:1}
.pill {display:inline-block; background:white; border-radius:14px; padding:4px 16px;
       font-weight:700; margin:10px 0}
</style>
<div class="hero"><h1>Nilai Akhir Calculator 💖</h1>
<p>Isi bobot & nilai kamu, hasilnya langsung muncul ✨</p></div>
""", unsafe_allow_html=True)

def reset_bobot():
    for k, _, d in KOMPONEN:
        st.session_state[f"b_{k}"] = d

def reset_semua():
    reset_bobot()
    for k, _, _ in KOMPONEN:
        st.session_state[f"n_{k}"] = 0.0

for k, _, d in KOMPONEN:
    st.session_state.setdefault(f"b_{k}", d)
    st.session_state.setdefault(f"n_{k}", 0.0)

h = st.columns([2, 1, 1])
h[1].caption("Bobot (%)")
h[2].caption("Nilai (0-100)")
for k, label, _ in KOMPONEN:
    c = st.columns([2, 1, 1])
    c[0].markdown(f"**{label}**")
    c[1].number_input("bobot", 0, 100, step=1, key=f"b_{k}", label_visibility="collapsed")
    c[2].number_input("nilai", 0.0, 100.0, step=1.0, key=f"n_{k}", label_visibility="collapsed")

total = sum(st.session_state[f"b_{k}"] for k, _, _ in KOMPONEN)
b1, b2 = st.columns(2)
b1.button("🔄 Reset semua", on_click=reset_semua, use_container_width=True)
b2.button("⚖️ Bobot default", on_click=reset_bobot, use_container_width=True, type="primary")

if total != 100:
    st.warning(f"Total bobot sekarang {total}%. Harus pas 100% ya 🥺")
else:
    st.success("Total bobot: 100% ✅")
    akhir = sum(st.session_state[f"b_{k}"] / 100 * st.session_state[f"n_{k}"] for k, _, _ in KOMPONEN)
    huruf, ip, pesan = cari_grade(akhir)
    lulus = akhir >= 55
    st.markdown(f"""
<div class="result">
  <div style="font-weight:700;letter-spacing:2px">HASIL KAMU</div>
  <div class="circle">{huruf}</div>
  <div class="score">{akhir:.2f}</div>
  <div style="opacity:.85">nilai akhir · bobot mutu {ip:.2f}</div>
  <div class="pill" style="color:{'#1FAF7A' if lulus else '#E5173F'}">{'✅ LULUS' if lulus else '❌ BELUM LULUS'}</div>
  <div style="font-weight:700;font-size:18px">{pesan}</div>
</div>""", unsafe_allow_html=True)
    st.progress(min(akhir / 100, 1.0))
