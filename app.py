import streamlit as st
import pandas as pd
import time
# =====================================
# KONFIGURASI HALAMAN
# =====================================

st.set_page_config(
    page_title="NusaFind",
    page_icon="🌴",
    layout="wide"
)

def choiceAlgorithm(c : str):
    if c == "iterative":
    #    blom diisi entar ya
        print ("iterative")
    elif c == "rekursif":
    # blom
        print("iya")
    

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
# rekusifnya
def naive_recursive(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0 or m > n:
        return [], 0

    # Fungsi rekursif dalam (pengganti loop while j < m)
    def match_chars(i, j, comparisons):
        comparisons += 1
        if text[i + j] != pattern[j]:
            return False, comparisons
        if j + 1 == m:
            return True, comparisons
        return match_chars(i, j + 1, comparisons)

    # Fungsi rekursif luar (pengganti loop for i in range(n - m + 1))
    def search_index(i, positions, comparisons):
        if i > n - m:
            return positions, comparisons

        is_match, comparisons = match_chars(i, 0, comparisons)
        if is_match:
            positions.append(i)

        return search_index(i + 1, positions, comparisons)

    return search_index(0, [], 0)


# =====================================
# MEMUAT DATASET
# =====================================

df = pd.read_csv("tourism_with_id.csv")
df["Description"] = df["Description"].fillna("")


# =====================================
# CSS TAMPILAN
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #F5F8F5;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #164E3D, #2D8063);
    padding: 35px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 8px;
}

.hero p {
    color: #E4F1E9;
    font-size: 16px;
}

.section-title {
    color: #205B46;
    font-size: 23px;
    font-weight: bold;
    margin-top: 15px;
    margin-bottom: 8px;
}

.result-card {
    background-color: white;
    border: 1px solid #DCE8DF;
    border-left: 5px solid #2D8063;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 13px;
}

.result-card h4 {
    color: #205B46;
    margin: 0 0 8px 0;
}

.result-card p {
    color: #52665A;
    margin: 4px 0;
}

div.stButton > button {
    background-color: #247653;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
    padding: 10px;
}

div.stButton > button:hover {
    background-color: #164E3D;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# HEADER NUSAFIND
# =====================================

st.markdown("""
<div class="hero">
    <h1>🌴 NusaFind</h1>
    <p>
        Temukan keindahan wisata Indonesia
        melalui pencarian kata kunci pada deskripsi destinasi.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================
# BAGIAN PENCARIAN
# =====================================

st.markdown(
    '<div class="section-title">🔎 Cari Destinasi Wisata</div>',
    unsafe_allow_html=True
)

st.write(
    "Masukkan kata kunci untuk menemukan destinasi wisata "
    "yang sesuai dengan keinginanmu."
)

keyword = st.text_input(
    "Kata kunci",
    placeholder="Contoh: pantai, gunung, museum",
    label_visibility="collapsed"
)

# input size
size = st.number_input(
    "Input Size (Jumlah Data)",
    min_value=1,
    max_value=len(df),
    value=50,
    step=25
)

cari = st.button(
    "Cari Destinasi",
    use_container_width=True,
    type="primary"
)


# =====================================
# PROSES PENCARIAN
# =====================================

if cari:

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
                keyword.strip().lower()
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


        # =====================================
        # STATISTIK PENCARIAN
        # =====================================

        st.divider()

        st.markdown(
            '<div class="section-title">📊 Statistik Pencarian</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Data Dataset",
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
            "⏱️ Waktu Eksekusi",
            f"{execution_time:.4f} ms"
        )


        # =====================================
        # HASIL PENCARIAN
        # =====================================

        st.divider()

        st.markdown(
            '<div class="section-title">📍 Hasil Pencarian</div>',
            unsafe_allow_html=True
        )

        if len(results) > 0:

            st.success(
                f"Ditemukan {len(results)} destinasi wisata "
                f"untuk kata kunci '{keyword}'."
            )

            for result in results:

                st.markdown(f"""
                <div class="result-card">
                    <h4>📌 {result['Nama Destinasi']}</h4>
                    <p>📍 Kota: {result['Kota']}</p>
                    <p>🏷️ Kategori: {result['Kategori']}</p>
                    <p>🔎 Jumlah Kemunculan Kata Kunci:
                    {result['Jumlah Kemunculan']}</p>
                </div>
                """, unsafe_allow_html=True)

        else:

            st.warning(
                "Tidak ditemukan destinasi yang sesuai "
                "dengan kata kunci tersebut."
            )


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#718477; padding:10px;">
        <b>Kayla Sabrina - Mirza Zulfadhli - Mutiara Putri<b>
        <br>
        ---- Naive String Matching Algorithm ---- 
    </div>
    """,
    unsafe_allow_html=True
)
