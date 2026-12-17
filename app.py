"""
NusaFind - Backend API (Flask)
Pencarian kata kunci pada deskripsi destinasi wisata Indonesia
menggunakan Naive String Matching (iteratif & rekursif).

Jalankan:  python app.py
Default :  http://127.0.0.1:8084  (ubah via env PORT)
"""

import os
import time

import pandas as pd
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

# =====================================
# KONFIGURASI
# =====================================

DATASET_PATH = os.getenv("DATASET_PATH", "tourism_with_id.csv")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8084"))
DEFAULT_REPETITIONS = 3
BENCHMARK_SIZES = [25, 50, 100, 200, 300, 437]

ALGORITHMS = {"iteratif", "rekursif", "keduanya"}

app = Flask(__name__)
CORS(app)
app.json.ensure_ascii = False        # tampilkan karakter Unicode apa adanya
app.json.sort_keys = False           # pertahankan urutan field


# =====================================
# DATASET
# =====================================

def load_dataset(path):
    data = pd.read_csv(path)
    data["Description"] = data["Description"].fillna("")
    return data


df = load_dataset(DATASET_PATH)


# =====================================
# ALGORITMA NAIVE STRING MATCHING - ITERATIF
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
# ALGORITMA NAIVE STRING MATCHING - REKURSIF
# =====================================

def naive_recursive(text, pattern):
    n = len(text)
    m = len(pattern)

    positions = []
    comparisons = 0

    if m == 0 or m > n:
        return positions, comparisons

    def match_chars(i, j):
        nonlocal comparisons

        if j == m:
            return True

        comparisons += 1

        if text[i + j] != pattern[j]:
            return False

        return match_chars(i, j + 1)

    def search_index(start, end):
        if start > end:
            return

        if start == end:
            if match_chars(start, 0):
                positions.append(start)
            return

        mid = (start + end) // 2
        search_index(start, mid)
        search_index(mid + 1, end)

    search_index(0, n - m)

    positions.sort()
    return positions, comparisons


# =====================================
# PROSES PENCARIAN
# =====================================

def search_dataset(data, keyword, algorithm):
    """algorithm: 'iteratif' atau 'rekursif'."""
    matcher = naive_string_matching if algorithm == "iteratif" else naive_recursive

    results = []
    total_comparisons = 0

    for _, row in data.iterrows():
        description = str(row["Description"]).lower()
        positions, comparisons = matcher(description, keyword)
        total_comparisons += comparisons

        if positions:
            results.append({
                "nama_destinasi": row["Place_Name"],
                "kota": row["City"],
                "kategori": row["Category"],
                "jumlah_kemunculan": len(positions),
            })

    return results, total_comparisons


def run_search(data, keyword, algorithm):
    """Jalankan satu algoritma dan ukur waktu eksekusinya."""
    start = time.perf_counter()
    results, comparisons = search_dataset(data, keyword, algorithm)
    elapsed_ms = (time.perf_counter() - start) * 1000

    return {
        "algoritma": algorithm,
        "jumlah_ditemukan": len(results),
        "perbandingan_karakter": comparisons,
        "waktu_eksekusi_ms": round(elapsed_ms, 4),
        "hasil": results,
    }


# =====================================
# BENCHMARK RUNNING TIME
# =====================================

def measure_running_time(data, keyword, algorithm, repetitions=DEFAULT_REPETITIONS):
    times = []

    for _ in range(repetitions):
        start = time.perf_counter()
        search_dataset(data, keyword, algorithm)
        times.append((time.perf_counter() - start) * 1000)

    return sum(times) / len(times)


def build_benchmark_sizes(size):
    sizes = [x for x in BENCHMARK_SIZES if x <= size]
    sizes.append(size)
    return sorted(set(sizes))


def run_benchmark(keyword, algorithms, size, repetitions):
    rows = []

    for input_size in build_benchmark_sizes(size):
        sample = df.head(input_size)
        row = {"input_size": input_size}

        for algo in algorithms:
            row[f"{algo}_ms"] = round(
                measure_running_time(sample, keyword, algo, repetitions), 4
            )

        rows.append(row)

    return rows


# =====================================
# VALIDASI INPUT
# =====================================

class BadRequest(Exception):
    def __init__(self, message, status=400):
        super().__init__(message)
        self.message = message
        self.status = status


def parse_params(source):
    keyword = str(source.get("keyword", "")).strip().lower()
    if not keyword:
        raise BadRequest("Parameter 'keyword' wajib diisi.")

    algorithm = str(source.get("algorithm", "iteratif")).strip().lower()
    if algorithm not in ALGORITHMS:
        raise BadRequest(
            f"Parameter 'algorithm' tidak valid. Pilihan: {sorted(ALGORITHMS)}."
        )

    try:
        size = int(source.get("size", min(50, len(df))))
        repetitions = int(source.get("repetitions", DEFAULT_REPETITIONS))
    except (TypeError, ValueError):
        raise BadRequest("Parameter 'size' dan 'repetitions' harus berupa bilangan bulat.")

    if not 1 <= size <= len(df):
        raise BadRequest(f"Parameter 'size' harus antara 1 dan {len(df)}.")
    if not 1 <= repetitions <= 20:
        raise BadRequest("Parameter 'repetitions' harus antara 1 dan 20.")

    return keyword, algorithm, size, repetitions


@app.get("/")
def index():
    return send_from_directory("frontend", "index.html")

@app.errorhandler(BadRequest)
def handle_bad_request(err):
    return jsonify({"error": err.message}), err.status


@app.errorhandler(404)
def handle_not_found(_):
    return jsonify({"error": "Endpoint tidak ditemukan."}), 404


@app.errorhandler(405)
def handle_method_not_allowed(_):
    return jsonify({"error": "Method tidak diizinkan untuk endpoint ini."}), 405


# =====================================
# ENDPOINT
# =====================================
@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "dataset": os.path.basename(DATASET_PATH),
        "total_data": len(df),
    })


@app.route("/api/search", methods=["GET", "POST"])
def search():
    """
    Pencarian destinasi.
    GET  : /api/search?keyword=pantai&algorithm=iteratif&size=100
    POST : JSON {"keyword": "pantai", "algorithm": "keduanya", "size": 100}

    Untuk algorithm=keduanya, kedua algoritma dijalankan pada data yang sama.
    """
    source = request.get_json(silent=True) or {} if request.method == "POST" else request.args
    keyword, algorithm, size, _ = parse_params(source)

    data_input = df.head(size)
    names = ["iteratif", "rekursif"] if algorithm == "keduanya" else [algorithm]
    runs = {name: run_search(data_input, keyword, name) for name in names}

    # Hasil utama: algoritma yang dipilih (iteratif bila 'keduanya')
    main = runs[names[0]]

    response = {
        "keyword": keyword,
        "algorithm": algorithm,
        "input_size": len(data_input),
        "jumlah_ditemukan": main["jumlah_ditemukan"],
        "perbandingan_karakter": main["perbandingan_karakter"],
        "waktu_eksekusi_ms": main["waktu_eksekusi_ms"],
        "hasil": main["hasil"],
    }

    if algorithm == "keduanya":
        response["perbandingan_algoritma"] = {
            name: {
                "perbandingan_karakter": r["perbandingan_karakter"],
                "waktu_eksekusi_ms": r["waktu_eksekusi_ms"],
                "jumlah_ditemukan": r["jumlah_ditemukan"],
            }
            for name, r in runs.items()
        }

    return jsonify(response)


@app.route("/api/benchmark", methods=["GET", "POST"])
def benchmark():
    """
    Benchmark running time (rata-rata dari N kali percobaan) untuk beberapa input size.
    GET  : /api/benchmark?keyword=pantai&algorithm=keduanya&size=200&repetitions=3
    """
    source = request.get_json(silent=True) or {} if request.method == "POST" else request.args
    keyword, algorithm, size, repetitions = parse_params(source)

    names = ["iteratif", "rekursif"] if algorithm == "keduanya" else [algorithm]
    rows = run_benchmark(keyword, names, size, repetitions)

    return jsonify({
        "keyword": keyword,
        "algorithm": algorithm,
        "repetitions": repetitions,
        "satuan": "ms",
        "hasil": rows,
    })


# =====================================
# MAIN
# =====================================

if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=False)