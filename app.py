# ============================================
# APLIKASI INTERAKTIF PENENTUAN pH
# BERBASIS STREAMLIT
# ============================================

import streamlit as st
import math

st.set_page_config(
    page_title="Aplikasi Penentuan pH",
    page_icon="🧪",
    layout="centered"
)

st.title("🧪 Aplikasi Interaktif Penentuan pH")
st.write("Menghitung pH larutan dengan metode input ganda")

# ============================================
# PILIH JENIS LARUTAN
# ============================================

menu = st.selectbox(
    "Pilih Jenis Larutan",
    [
        "Asam Kuat",
        "Asam Lemah",
        "Basa Kuat",
        "Basa Lemah",
        "Buffer Asam",
        "Buffer Basa"
    ]
)

metode = st.radio(
    "Metode Input",
    ["Molaritas", "Mol dan Volume"]
)

# ============================================
# ASAM KUAT
# ============================================

if menu == "Asam Kuat":

    st.subheader("Perhitungan pH Asam Kuat")

    if metode == "Molaritas":
        M = st.number_input("Masukkan molaritas asam (M)", min_value=0.0)

        if st.button("Hitung pH"):
            H = M
            ph = -math.log10(H)

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk ASAM KUAT")

    else:
        mol = st.number_input("Masukkan jumlah mol", min_value=0.0)
        volume = st.number_input("Masukkan volume (L)", min_value=0.0001)

        if st.button("Hitung pH"):
            H = mol / volume
            ph = -math.log10(H)

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk ASAM KUAT")

# ============================================
# ASAM LEMAH
# ============================================

elif menu == "Asam Lemah":

    st.subheader("Perhitungan pH Asam Lemah")

    Ka = st.number_input("Masukkan nilai Ka", min_value=0.0, format="%e")

    if metode == "Molaritas":
        M = st.number_input("Masukkan molaritas asam (M)", min_value=0.0)

        if st.button("Hitung pH"):
            H = math.sqrt(Ka * M)
            ph = -math.log10(H)

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk ASAM LEMAH")

    else:
        mol = st.number_input("Masukkan jumlah mol", min_value=0.0)
        volume = st.number_input("Masukkan volume (L)", min_value=0.0001)

        if st.button("Hitung pH"):
            M = mol / volume
            H = math.sqrt(Ka * M)
            ph = -math.log10(H)

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk ASAM LEMAH")

# ============================================
# BASA KUAT
# ============================================

elif menu == "Basa Kuat":

    st.subheader("Perhitungan pH Basa Kuat")

    if metode == "Molaritas":
        M = st.number_input("Masukkan molaritas basa (M)", min_value=0.0)

        if st.button("Hitung pH"):
            OH = M
            poh = -math.log10(OH)
            ph = 14 - poh

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BASA KUAT")

    else:
        mol = st.number_input("Masukkan jumlah mol", min_value=0.0)
        volume = st.number_input("Masukkan volume (L)", min_value=0.0001)

        if st.button("Hitung pH"):
            OH = mol / volume
            poh = -math.log10(OH)
            ph = 14 - poh

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BASA KUAT")

# ============================================
# BASA LEMAH
# ============================================

elif menu == "Basa Lemah":

    st.subheader("Perhitungan pH Basa Lemah")

    Kb = st.number_input("Masukkan nilai Kb", min_value=0.0, format="%e")

    if metode == "Molaritas":
        M = st.number_input("Masukkan molaritas basa (M)", min_value=0.0)

        if st.button("Hitung pH"):
            OH = math.sqrt(Kb * M)
            poh = -math.log10(OH)
            ph = 14 - poh

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BASA LEMAH")

    else:
        mol = st.number_input("Masukkan jumlah mol", min_value=0.0)
        volume = st.number_input("Masukkan volume (L)", min_value=0.0001)

        if st.button("Hitung pH"):
            M = mol / volume
            OH = math.sqrt(Kb * M)
            poh = -math.log10(OH)
            ph = 14 - poh

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BASA LEMAH")

# ============================================
# BUFFER ASAM
# ============================================

elif menu == "Buffer Asam":

    st.subheader("Perhitungan pH Buffer Asam")

    Ka = st.number_input("Masukkan nilai Ka", min_value=0.0, format="%e")

    if metode == "Molaritas":

        asam = st.number_input("Molaritas asam lemah (M)", min_value=0.0)
        garam = st.number_input("Molaritas garam (M)", min_value=0.0)

        if st.button("Hitung pH"):
            pKa = -math.log10(Ka)
            ph = pKa + math.log10(garam / asam)

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BUFFER ASAM")

    else:

        mol_asam = st.number_input("Mol asam lemah", min_value=0.0)
        mol_garam = st.number_input("Mol garam", min_value=0.0)
        volume = st.number_input("Volume total (L)", min_value=0.0001)

        if st.button("Hitung pH"):
            asam = mol_asam / volume
            garam = mol_garam / volume

            pKa = -math.log10(Ka)
            ph = pKa + math.log10(garam / asam)

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BUFFER ASAM")

# ============================================
# BUFFER BASA
# ============================================

elif menu == "Buffer Basa":

    st.subheader("Perhitungan pH Buffer Basa")

    Kb = st.number_input("Masukkan nilai Kb", min_value=0.0, format="%e")

    if metode == "Molaritas":

        basa = st.number_input("Molaritas basa lemah (M)", min_value=0.0)
        garam = st.number_input("Molaritas garam (M)", min_value=0.0)

        if st.button("Hitung pH"):
            pKb = -math.log10(Kb)

            poh = pKb + math.log10(garam / basa)
            ph = 14 - poh

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BUFFER BASA")

    else:

        mol_basa = st.number_input("Mol basa lemah", min_value=0.0)
        mol_garam = st.number_input("Mol garam", min_value=0.0)
        volume = st.number_input("Volume total (L)", min_value=0.0001)

        if st.button("Hitung pH"):
            basa = mol_basa / volume
            garam = mol_garam / volume

            pKb = -math.log10(Kb)

            poh = pKb + math.log10(garam / basa)
            ph = 14 - poh

            st.success(f"pH = {ph:.2f}")
            st.info("Larutan termasuk BUFFER BASA")

# ============================================
# FOOTER
# ============================================

st.markdown("---")
st.caption("Project Python - Aplikasi Interaktif Penentuan pH")
