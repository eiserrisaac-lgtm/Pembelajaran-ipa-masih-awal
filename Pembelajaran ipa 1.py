import streamlit as st

st.title("Contoh Widget Streamlit")

st.header("1. st.radio")
pilihan_radio = st.radio(
    "Pilih salah satu opsi:",
    ["Opsi 1", "Opsi 2", "Opsi 3"]
)
st.write(f"Anda memilih: {pilihan_radio}")

st.header("2. st.button")
if st.button('Tekan Tombol Ini'):
    st.write('Tombol berhasil ditekan!')
else:
    st.write('Tombol belum ditekan.')

st.header("3. st.tabs")
tab1, tab2, tab3 = st.tabs(["Tab Pertama", "Tab Kedua", "Tab Ketiga"])

with tab1:
    st.write("Ini adalah konten untuk tab pertama.")
    st.info("Anda bisa menempatkan widget atau konten lain di sini.")

with tab2:
    st.write("Konten di tab kedua mungkin berbeda.")
    st.success("Sangat fleksibel!")

with tab3:
    st.write("Tab ketiga untuk informasi tambahan.")
    st.warning("Hati-hati dengan terlalu banyak tab.")
