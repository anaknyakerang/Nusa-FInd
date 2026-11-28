
import streamlit as st
import pandas as pd
import time


# =====================================
# ALGORITMA NAIVE STRING MATCHING
# =====================================

def naive_string_matching(text, pattern):

    n = len(text)
    m = len(pattern)

    positions = []
    comparisons = 0

    if m == 0 or m > n:
        return positions, comparisons

    for i in range(n - m + 1):

        j = 0

        while j < m:
            comparisons += 1

            if text[i + j] != pattern[j]:
                break

            j += 1

        if j == m:
            positions.append(i)

    return positions, comparisons


# =====================================
# MEMUAT DATASET
# =====================================

df = pd.read_csv("tourism_with_id.csv")


# =====================================
# TAMPILAN NUSAFIND
# =====================================

st.set_page_config(
    page_title="NusaFind",
    page_icon="🌴",
    layout="wide"
)

st.title("🌴 NusaFind")

st.write(
    "Temukan destinasi wisata Indonesia "
    "berdasarkan kata kunci pada deskripsinya."
)

st.divider()

# Input kata kunci
keyword = st.text_input(
    "Masukkan kata kunci wisata:",
    placeholder="Contoh: pantai, gunung, museum"
)

# Tombol pencarian
if st.button("🔍 Cari Destinasi"):

    if keyword.strip() == "":
        st.warning("Masukkan kata kunci terlebih dahulu.")

    else:

        results = []
        total_comparisons = 0

        start_time = time.perf_counter()

        # Memeriksa setiap destinasi
        for _, row in df.iterrows():

            description = str(row["Description"])

            positions, comparisons = naive_string_matching(
                description.lower(),
                keyword.lower()
            )

            total_comparisons += comparisons

            # Menyimpan destinasi yang ditemukan
            if len(positions) > 0:

                results.append({
                    "Nama Destinasi": row["Place_Name"],
                    "Kota": row["City"],
                    "Kategori": row["Category"],
                    "Jumlah Kemunculan": len(positions)
                })

        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        # Menampilkan hasil
        st.divider()
        st.subheader("Hasil Pencarian")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Destinasi",
            len(df)
        )

        col2.metric(
            "Destinasi Ditemukan",
            len(results)
        )

        col3.metric(
            "Perbandingan Karakter",
            total_comparisons
        )

        st.metric(
            "Waktu Eksekusi",
            f"{execution_time:.4f} ms"
        )

        if len(results) > 0:

            st.success(
                f"Ditemukan {len(results)} destinasi wisata!"
            )

            result_df = pd.DataFrame(results)

            st.dataframe(
                result_df,
                use_container_width=True
            )

        else:

            st.warning(
                "Tidak ditemukan destinasi yang sesuai."
            )
