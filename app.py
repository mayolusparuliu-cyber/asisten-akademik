import streamlit as st
from chatbot_engine import AcademicChatbot

st.set_page_config(page_title="Asisten Akademik", page_icon="🎓", layout="wide")
bot = AcademicChatbot()

st.title("🎓 Asisten Akademik Mahasiswa")
st.caption("Proyek UAS Kecerdasan Buatan | Metode Rule-Based dan Intent Recognition")
st.markdown("""
Selamat datang! Aplikasi ini membantu menjawab pertanyaan umum seputar administrasi dan kegiatan akademik.
Pilih contoh pertanyaan atau ketik pertanyaan Anda. Jawaban bersumber dari basis pengetahuan lokal,
bukan dari API eksternal.
""")

with st.sidebar:
    st.header("Petunjuk penggunaan")
    st.write("1. Ketik pertanyaan pada kolom chat.")
    st.write("2. Tekan Enter atau tombol kirim.")
    st.write("3. Baca jawaban dan detail proses pengenalan intent.")
    st.info("Gunakan portal akademik/keterangan resmi kampus untuk tanggal, nilai, tagihan, dan data pribadi yang spesifik.")
    st.subheader("Topik yang didukung")
    for item in bot.knowledge.values():
        st.write("• " + item["label"])

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("details"):
            with st.expander("Lihat proses AI"):
                st.json(message["details"])

prompt = st.chat_input("Contoh: Bagaimana cara mengisi KRS?")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    result = bot.respond(prompt)
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["answer"],
        "details": {
            "intent_terdeteksi": result["intent"],
            "skor_kecocokan": result["score"],
            "kata_kunci_cocok": result["matched"],
            "teks_setelah_normalisasi": result["normalized"],
            "fallback": result["fallback"]
        }
    })
    st.rerun()

st.divider()
st.subheader("Coba pertanyaan")
examples = [
    "Bagaimana cara mengisi KRS?",
    "Kapan jadwal UAS?",
    "Bagaimana cara mengecek nilai?",
    "Di mana melihat kalender akademik?"
]
cols = st.columns(2)
for i, example in enumerate(examples):
    if cols[i % 2].button(example, use_container_width=True):
        result = bot.respond(example)
        st.session_state.messages.append({"role": "user", "content": example})
        st.session_state.messages.append({
            "role": "assistant", "content": result["answer"],
            "details": {"intent_terdeteksi": result["intent"], "skor_kecocokan": result["score"],
                        "kata_kunci_cocok": result["matched"],
                        "teks_setelah_normalisasi": result["normalized"], "fallback": result["fallback"]}
        })
        st.rerun()

if st.button("Hapus percakapan"):
    st.session_state.messages = []
    st.rerun()

st.caption("Catatan: prototipe akademik. Sistem belum terhubung ke SIAKAD, LMS, data dosen, atau sistem keuangan kampus.")
