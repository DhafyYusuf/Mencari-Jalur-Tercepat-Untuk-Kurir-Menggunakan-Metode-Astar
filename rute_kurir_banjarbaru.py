import osmnx as ox
import networkx as nx
import folium
import time

def cari_rute_terpendek(nama_lokasi, alamat_awal, alamat_tujuan):
    """
    Fungsi utama untuk mencari dan memvisualisasikan rute terpendek antara dua alamat.
    """
    print("Mulai proses pencarian rute...")

    # 1. Mengunduh data jaringan jalan dari OpenStreetMap
    try:
        print(f"Mengunduh data peta untuk '{nama_lokasi}'...")

        G = ox.graph_from_place(nama_lokasi, network_type='all')
        print("Data peta berhasil diunduh.")
    except Exception as e:
        print(f"Gagal mengunduh data peta. Pastikan nama lokasi benar. Error: {e}")
        return

    # 2. Mengubah alamat menjadi koordinat (latitude, longitude)
    try:
        print(f"Mencari koordinat untuk '{alamat_awal}'...")
        start_coords = ox.geocode(alamat_awal)
        
        print(f"Mencari koordinat untuk '{alamat_tujuan}'...")
        end_coords = ox.geocode(alamat_tujuan)
        print("Koordinat berhasil ditemukan.")
    except Exception as e:
        print(f"Gagal menemukan koordinat. Pastikan alamat lengkap dan benar. Error: {e}")
        return

    # 3. Menemukan node (persimpangan) terdekat di jaringan jalan dari koordinat
    start_node = ox.nearest_nodes(G, start_coords[1], start_coords[0])
    end_node = ox.nearest_nodes(G, end_coords[1], end_coords[0])

    # 4. Menjalankan algoritma A* untuk mencari rute terpendek
    # NetworkX sudah memiliki implementasi A* yang efisien.
    # 'length' digunakan sebagai 'beban' atau 'biaya' untuk setiap ruas jalan.
    try:
        print("Menghitung rute terpendek menggunakan algoritma A*...")
        start_time = time.time()
        # Menggunakan algoritma A* dari networkx
        route = nx.astar_path(G, start_node, end_node, weight='length')
        end_time = time.time()
        print(f"Rute ditemukan dalam {end_time - start_time:.4f} detik.")
    except nx.NetworkXNoPath:
        print("Gagal menemukan rute antara dua titik tersebut.")
        return

    # 5. Membuat UI Peta dengan Folium
    print("Membuat visualisasi peta...")
    
    # Membuat peta yang berpusat di antara titik awal dan tujuan
    avg_lat = (start_coords[0] + end_coords[0]) / 2
    avg_lon = (start_coords[1] + end_coords[1]) / 2
    m = folium.Map(location=[avg_lat, avg_lon], zoom_start=13)

    # Menambahkan penanda untuk titik awal dan tujuan
    folium.Marker(
        location=start_coords,
        popup=f"Awal: {alamat_awal}",
        icon=folium.Icon(color='green', icon='play')
    ).add_to(m)

    folium.Marker(
        location=end_coords,
        popup=f"Tujuan: {alamat_tujuan}",
        icon=folium.Icon(color='red', icon='stop')
    ).add_to(m)
    
    # Menggambar garis rute di peta
    route_coords = [(G.nodes[node]['y'], G.nodes[node]['x']) for node in route]
    folium.PolyLine(
        locations=route_coords,
        weight=5,
        color='green',
        opacity=0.7
    ).add_to(m)
    
    # Menyimpan peta sebagai file HTML
    nama_file = "peta_rute_banjarbaru.html"
    m.save(nama_file)
    print(f"\n===================================")
    print(f"🎉 Sukses! Peta telah disimpan sebagai '{nama_file}'.")
    print(f"Silakan buka file tersebut di browser Anda untuk melihat hasilnya.")
    print(f"===================================")


def main():
    # --- LOKASI BARU: BANJARBARU, KALIMANTAN SELATAN ---
    
    # Tentukan area pencarian peta.
    nama_lokasi_peta = "Banjarbaru, Kalimantan Selatan"
    
    # Tentukan alamat awal dan tujuan yang spesifik.
    alamat_titik_awal = "FMIPA ULM"
    alamat_titik_tujuan = "Gedung K H Idham Khalid"

    # Panggil fungsi utama
    cari_rute_terpendek(nama_lokasi_peta, alamat_titik_awal, alamat_titik_tujuan)


if __name__ == "__main__":
    main()