import geopandas as gpd
import warnings


def convert_cad_to_geojson(input_file, output_file, assumed_crs=None):
    print(f"Membaca file CAD: {input_file}...")

    try:
        # Membaca file menggunakan Geopandas (mendukung DXF secara bawaan, dan DWG jika driver GDAL mendukung)
        # Parameter 'layer' bisa disesuaikan jika ingin mengekstrak layer spesifik (misal: layer='entities')
        gdf = gpd.read_file(input_file)

        # 1. Mendeteksi Global Spatial Reference (CRS)
        current_crs = gdf.crs

        if current_crs:
            print(f"[SUCCESS] CRS bawaan terdeteksi: {current_crs.name} ({current_crs.srs})")
        else:
            print("[WARNING] Tidak ada referensi spasial (CRS) yang terdeteksi di dalam file DWG/DXF.")
            print("File CAD sering kali digambar tanpa meta-data sistem koordinat.")

            if assumed_crs:
                print(f"[INFO] Menerapkan CRS yang Anda asumsikan/berikan: EPSG:{assumed_crs}")
                # Mengatur CRS awal (bukan konversi, tapi memberi tahu Python ini koordinat apa)
                gdf.set_crs(epsg=assumed_crs, inplace=True, allow_override=True)
            else:
                raise ValueError(
                    "Gagal memproses: Anda harus memberikan nilai 'assumed_crs' (misal: 32750 untuk UTM 50S) karena file CAD tidak memilikinya.")

        # 2. Mengonversi ke WGS 84 (EPSG:4326)
        print("Mengonversi koordinat geometri ke WGS 84 (EPSG:4326)...")
        gdf_wgs84 = gdf.to_crs(epsg=4326)

        # Geopandas kadang membaca CAD dengan dimensi Z (3D). GeoJSON WGS84 umumnya 2D.
        # Jika ada error geometri saat export, Anda bisa menggunakan baris ini untuk memaksa 2D:
        # force_2d_wkb = lambda geom: wkb.loads(wkb.dumps(geom, output_dimension=2))

        # 3. Menyimpan ke GeoJSON
        gdf_wgs84.to_file(output_file, driver="GeoJSON")
        print(f"[SUCCESS] File berhasil dikonversi dan disimpan di: {output_file}")

    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan: {e}")


# ==========================================
# CARA PENGGUNAAN
# ==========================================
if __name__ == "__main__":
    # Ganti dengan path file DWG Anda (atau DXF jika GDAL Anda tidak membaca DWG)
    file_input = "input.dwg"
    file_output = "output.geojson"

    # Jika file DWG Anda tidak memiliki CRS, masukkan EPSG asli tempat gambar tersebut diukur.
    # Contoh: Jika digambar di area Indonesia dengan sistem UTM Zona 50S, gunakan 32750.
    # Jika Anda yakin DWG-nya sudah memiliki metadata lokasi, biarkan None.
    epsg_awal = 32750  # Ubah sesuai zona UTM/koordinat lokal file DWG Anda

    convert_cad_to_geojson(file_input, file_output, assumed_crs=epsg_awal)