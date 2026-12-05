# Asisten Akademik Mahasiswa — Proyek UAS Kecerdasan Buatan

## Identitas
- Nama: Mayolus Paru Liu
- NIM: 241011403286
- Kelas: 05TPLP012
- Kategori: D — Chatbot / Virtual Assistant

## Metode
- Intent recognition berbasis pencocokan frasa/kata kunci.
- Rule-based response menggunakan basis pengetahuan lokal (`knowledge_base.json`).
- Fallback untuk input kosong, tidak dikenal, atau ambigu.
- Penjelasan proses tersedia pada panel "Lihat proses AI".

## Menjalankan aplikasi (Windows / VS Code)
1. Ekstrak folder proyek.
2. Buka folder `UAS_AI_Asisten_Akademik` di VS Code.
3. Buka Terminal > New Terminal.
4. Buat virtual environment (opsional tetapi disarankan):
   `python -m venv .venv`
5. Aktifkan:
   PowerShell: `.venv\Scripts\Activate.ps1`
6. Instal dependensi:
   `pip install -r requirements.txt`
7. Jalankan:
   `streamlit run app.py`
8. Browser akan membuka aplikasi Streamlit. Jika tidak, buka alamat lokal yang muncul di terminal.

## Struktur
- `app.py`: antarmuka Streamlit.
- `chatbot_engine.py`: normalisasi, pengenalan intent, aturan fallback, dan pembentukan jawaban.
- `knowledge_base.json`: 10 intent, kata kunci, dan jawaban.
- `test_chatbot.py`: pengujian otomatis.
- `requirements.txt`: dependensi.
- `Laporan_UAS_AI_Asisten_Akademik.pdf`: laporan proyek.

## Batasan
Aplikasi adalah prototipe berbasis pengetahuan lokal. Aplikasi tidak mengambil jadwal, nilai, tagihan, atau data pribadi dari sistem kampus. Informasi faktual yang berubah harus diperiksa melalui kanal resmi.

## Pengungkapan penggunaan AI generatif
AI generatif digunakan sebagai alat bantu penyusunan awal struktur kode, dokumentasi, dan draf laporan. Mahasiswa wajib membaca, menjalankan, menguji, memahami, serta menyesuaikan hasil dengan implementasi dan arahan dosen.
