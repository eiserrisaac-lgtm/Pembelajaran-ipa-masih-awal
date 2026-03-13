import streamlit as st

st.title("Pembelajaran IPA SMP")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Beranda", "Materi", "Video Pembelajaran", "Eksperimen"]
)

#Beranda
if menu == "Beranda":
  st.header ("Selamat Datang")

  st.write("""
  Web ini membantu siswa SMP belajar IPA.

  Di Web ini terdapat:
  - Materi Pembelajaran untuk kelas 7 dan 8
  - Video Pembelajaran dari youtube
  - link contoh soal
  - Eksperimen Sederhana
  """)

#MATERI
Materi = st.sidebar.selectbox(
    "Pilih Materi",
    ["Kelas 7", "Kelas 8"]
)

if Materi == "Kelas 7":
  tab1, tab2, tab3 = st.tabs(["Zat dan perubahan-nya", "Suhu, Kalor, dan Pemuaian", "Gerak dan Gaya"]
)

  with tab1:
    st.header("Perubahan Wujud Zat")
    st.write("Zat dapat berada dalam tiga wujud yang berbeda : padat, cair, dan gas. Contoh wujud zat yang sederhana dan mudah kamu pahami adalah air. Ketika dalam bentuk bongkahan es, maka es tersebut dikatakan dalam wujud padat. Tetapi, ketika dipanaskan es tersebut akan berubah kembali menjadi air. Air tersebut dikatakan dalam wujud cair. Ketika dipanaskan pada suhu 100°C, air akan berubah menjadi uap air. Uap air dikatakan dalam wujud gas.")
    st.write("Contoh perubahan wujud zat: ")

    st.write("Es - Air (Mencair)")
    st.write("Air - Uap (Menguap)")
    st.write("Uap - Air (Mengembun)")
    st.write("Air - Es (Membeku)")

  with tab2:
    st.header("Suhu, Kalor, dan Pemuaian")
    st.write("Suhu adalah derajat panas/dingin suatu benda yang diukur dengan termometer, sementara kalor adalah energi panas yang berpindah dari benda bersuhu tinggi ke rendah. Kenaikan suhu akibat menerima kalor menyebabkan pemuaian (pertambahan ukuran) pada zat padat, cair, dan gas. Kebalikannya, penurunan suhu menyebabkan penyusutan.")
  
    st.write("1. Suhu")
    st.write("Tingkat derajat panas atau dingin suatu benda. Indra perasa tidak dapat mengukur suhu secara akurat, sehingga digunakan termometer.")
    st.write("Satuan : Celsius (C), Fahrenheit (F), Reamur (R), dan Kelvin (K) sebagai satuan internasional.")

    st.write("2. Kalor")
    st.write("Energi panas yang berpindah dari benda bersuhu lebih tinggi ke benda bersuhu lebih rendah.")
    st.write("Rumus kalor : Q = m.c.Delta T")
    st.write("m = massa benda")
    st.write("c = kalor jenis")
    st.write("Delta T = perubahan suhu")

    st.write("3. Pemuaian")
    st.write("Bertambahnya ukuran benda (panjang, luas, atau volume) akibat kenaikan suhu atau benda menerima kalor.")
    st.write("Jenis-jenis pemuaian =")

    st.write("Zat Padat: Pemuaian panjang, luas, dan volume")
    st.write("Zat Cair: Pemuaian volume")
    st.write("Zat Gas: Pemuaian volume dan tekanan")

  with tab3:
    st.header("Gerak dan gaya")
    st.write("Konsep Gerak =")
    st.write("Gerak adalah perubahan posisi benda terhadap titik acuan tertentu.")
    st.write("Konsep Gaya =")
    st.write("Gaya adalah tarikan atau dorongan yang dapat menyebabkan benda bergerak, berhenti, berubah arah, atau berubah bentuk.")

elif Materi == "Kelas 8":
  tab1, tab2, tab3 = st.tabs (["Pengenalan sel", "Struktur dan fungsi tubuh makhluk hidup", "Usaha dan energi"]
)


#VIDEO
if menu == "Video Pembelajaran":

  st.header("Video Pembelajaran IPA")

  st.write("Tonton Video Berikut:")

  st.subheader("Video 1")
  st.video("https://youtu.be/CfwPsKdC5w8?si=HACyFoszZuhs8oSg")

  st.subheader("Video 2")
  st.video("https://youtu.be/W_6v-1MxuGc?si=83GAZAc-f845aZmC")

#EKSPERIMEN
if menu == "Eksperimen":

  st.header("Eksperimen IPA")

  st.write("""
  Percobaan: Mengamati Perubahan Wujud Zat
  """)

  st.write("Langkah-langkah")
  st.write("1. Ambil beberapa Es Batu")
  st.write("2. Letakkan di dalam gelas")
  st.write("3. Diamkan selama 5 menit")
  st.write("4. Amati perubahan yang terjadi.")

  st.info("Apa yang terjadi pada es batu tersebut?")

