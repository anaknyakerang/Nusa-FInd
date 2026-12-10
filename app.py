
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


# =====================================
# PILIHAN ALGORITMA
# =====================================

def choiceAlgorithm(c: str):

    if c == "Iteratif":
        return "iterative"

    elif c == "Rekursif":
        return "rekursif"

    else:
        return "keduanya"


# =====================================
# ALGORITMA NAIVE STRING MATCHING
# ITERATIF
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
# ALGORITMA NAIVE STRING MATCHING
# REKURSIF
# =====================================

def naive_recursive(text, pattern):

    n = len(text)
    m = len(pattern)

    positions = []
    comparisons = 0

    if m == 0 or m > n:
        return positions, comparisons

    # Rekursif untuk membandingkan karakter
    def match_chars(i, j):

        nonlocal comparisons

        if j == m:
            return True

        comparisons += 1

        if text[i + j] != pattern[j]:
            return False

        return match_chars(i, j + 1)

    # Rekursif untuk memeriksa posisi pencarian
    def search_index(start, end):

        if start > end:
            return

        if start == end:

            if match_chars(start, 0):
                positions.append(start)

            return

        # Membagi rentang posisi menjadi dua
        mid = (start + end) // 2

        search_index(start, mid)

        search_index(mid + 1, end)

    search_index(0, n - m)

    return positions, comparisons


# =====================================
# FUNGSI PROSES PENCARIAN
# =====================================

def search_dataset(data, keyword, algorithm):

    results = []
    total_comparisons = 0

    for _, row in data.iterrows():

        description = str(row["Description"]).lower()

        if algorithm == "iterative":

            positions, comparisons = naive_string_matching(
                description,
                keyword
            )

        else:

            positions, comparisons = naive_recursive(
                description,
                keyword
            )

        total_comparisons += comparisons

        if len(positions) > 0:

            results.append({

                "Nama Destinasi": row["Place_Name"],

                "Kota": row["City"],

                "Kategori": row["Category"],

                "Jumlah Kemunculan": len(positions)

            })

    return results, total_comparisons


# =====================================
# FUNGSI MENGUKUR RUNNING TIME
# =====================================

def measure_running_time(
    data,
    keyword,
    algorithm,
    repetitions=3
):

    execution_times = []

    for _ in range(repetitions):

        start_time = time.perf_counter()

        search_dataset(
            data,
            keyword,
            algorithm
        )

        end_time = time.perf_counter()

        execution_time = (
            end_time - start_time
        ) * 1000

        execution_times.append(execution_time)

    return sum(execution_times) / len(execution_times)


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


# =====================================
# PILIHAN ALGORITMA
# =====================================

algorithm_choice = st.selectbox(
    "Pilih Algoritma",
    [
        "Iteratif",
        "Rekursif",
        "Bandingkan Keduanya"
    ]
)


# =====================================
# INPUT SIZE
# =====================================

size = st.number_input(
    "Input Size (Jumlah Data)",
    min_value=1,
    max_value=len(df),
    value=50,
    step=25
)


# =====================================
# TOMBOL PENCARIAN
# =====================================

cari = st.button(
    "🔍 Cari Destinasi",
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

        # Mengambil data sesuai input size
        data_input = df.head(int(size))

        pattern = keyword.strip().lower()

        selected_algorithm = choiceAlgorithm(
            algorithm_choice
        )


        # =====================================
        # MENJALANKAN ALGORITMA PILIHAN
        # =====================================

        start_time = time.perf_counter()

        if selected_algorithm == "iterative":

            results, total_comparisons = search_dataset(
                data_input,
                pattern,
                "iterative"
            )

        elif selected_algorithm == "rekursif":

            results, total_comparisons = search_dataset(
                data_input,
                pattern,
                "rekursif"
            )

        else:

            # Hasil pencarian utama menggunakan iteratif
            results, total_comparisons = search_dataset(
                data_input,
                pattern,
                "iterative"
            )

        end_time = time.perf_counter()

        execution_time = (
            end_time - start_time
        ) * 1000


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
            "Input Size",
            len(data_input)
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
        # PENGATURAN INPUT SIZE PENGUJIAN
        # =====================================

        benchmark_sizes = [
            x for x in [25, 50, 100, 200, 300, 437]
            if x <= int(size)
        ]

        if int(size) not in benchmark_sizes:
            benchmark_sizes.append(int(size))

        benchmark_sizes = sorted(set(benchmark_sizes))


        # =====================================
        # PERBANDINGAN RUNNING TIME
        # =====================================

        if selected_algorithm == "keduanya":

            st.divider()

            st.markdown(
                '<div class="section-title">⚖️ Perbandingan Running Time</div>',
                unsafe_allow_html=True
            )

            st.write(
                "Pengujian dilakukan menggunakan kata kunci "
                "dan data yang sama untuk kedua algoritma."
            )

            benchmark_results = []

            progress = st.progress(0)

            for index, input_size in enumerate(benchmark_sizes):

                sample_data = df.head(input_size)

                iterative_time = measure_running_time(
                    sample_data,
                    pattern,
                    "iterative"
                )

                recursive_time = measure_running_time(
                    sample_data,
                    pattern,
                    "rekursif"
                )

                benchmark_results.append({

                    "Input Size": input_size,

                    "Iteratif (ms)": iterative_time,

                    "Rekursif (ms)": recursive_time

                })

                progress.progress(
                    (index + 1) / len(benchmark_sizes)
                )

            progress.empty()

            benchmark_df = pd.DataFrame(benchmark_results)


            # TABEL PERBANDINGAN

            st.markdown("### 📋 Tabel Hasil Pengujian")

            st.dataframe(
                benchmark_df,
                use_container_width=True,
                hide_index=True
            )


            # GRAFIK PERBANDINGAN

            st.markdown("### 📈 Grafik Running Time")

            chart_data = benchmark_df.set_index("Input Size")

            st.line_chart(
                chart_data[
                    ["Iteratif (ms)", "Rekursif (ms)"]
                ],
                x_label="Input Size (Jumlah Destinasi)",
                y_label="Running Time (ms)"
            )


        # =====================================
        # RUNNING TIME ALGORITMA TUNGGAL
        # =====================================

        else:

            st.divider()

            st.markdown(
                '<div class="section-title">📈 Running Time Algoritma</div>',
                unsafe_allow_html=True
            )

            benchmark_results = []

            progress = st.progress(0)

            for index, input_size in enumerate(benchmark_sizes):

                sample_data = df.head(input_size)

                execution_time = measure_running_time(
                    sample_data,
                    pattern,
                    selected_algorithm
                )

                benchmark_results.append({

                    "Input Size": input_size,

                    "Running Time (ms)": execution_time

                })

                progress.progress(
                    (index + 1) / len(benchmark_sizes)
                )

            progress.empty()

            benchmark_df = pd.DataFrame(benchmark_results)


            # TABEL RUNNING TIME

            st.markdown("### 📋 Tabel Hasil Pengujian")

            st.dataframe(
                benchmark_df,
                use_container_width=True,
                hide_index=True
            )


            # GRAFIK RUNNING TIME

            st.markdown("### 📈 Grafik Running Time")

            chart_data = benchmark_df.set_index("Input Size")

            st.line_chart(
                chart_data["Running Time (ms)"],
                x_label="Input Size (Jumlah Destinasi)",
                y_label="Running Time (ms)"
            )


        # =====================================
        # KETERANGAN HASIL
        # =====================================

        st.info(
            "Running time pada tabel merupakan rata-rata dari "
            "3 kali pengujian untuk setiap input size. "
            "Hasil dapat berbeda tergantung kondisi komputer."
        )


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#718477; padding:10px;">
        <b>Kayla Sabrina - Mirza Zulfadhli - Mutiara Putri</b>
        <br>
        ---- Naive String Matching Algorithm ----
    </div>
    """,
    unsafe_allow_html=True
)
