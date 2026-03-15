import streamlit as st
from datetime import datetime
import os

# Konfigurasi halaman agar terlihat profesional
st.set_page_config(page_title="Kotak Pesan Rahasia", page_icon="✉️")

st.title("✉️ Kotak Pesan Rahasia")
st.write("Halo! Ini adalah website Python pertama saya. Tinggalkan pesan rahasia di bawah ini ya!")

# Input dari teman
nama = st.text_input("Siapa namamu? (Boleh pakai inisial)")
mood = st.select_slider("Gimana harimu?", 
                        options=["Buruk", "Biasa aja", "Oke", "Seru Banget!"])
pesan = st.text_area("Tulis pesanmu di sini...")

if st.button("Kirim Pesan 🚀"):
    if nama and pesan:
        # Simpan ke file teks sederhana
        waktu = datetime.now().strftime("%Y-%m-%d %H:%M")
        data_pesan = f"[{waktu}] {nama} (Mood: {mood}): {pesan}\n"
        
        with open("pesan_dari_teman.txt", "a") as f:
            f.write(data_pesan)
        
        st.success(f"Pesan berhasil dikirim, {nama}!")
        st.balloons() # Efek animasi balon
    else:
        st.warning("Isi nama dan pesannya dulu ya!")

# Bagian khusus untuk kamu (bisa disembunyikan nanti)
if st.checkbox("Lihat statistik kotak pesan"):
    if os.path.exists("pesan_dari_teman.txt"):
        with open("pesan_dari_teman.txt", "r") as f:
            st.text(f.read())
    else:
        st.info("Belum ada pesan yang masuk.")