import streamlit as st
import pandas as pd
import os

# Konfigurasi Halaman (Layout melebar agar deskripsi bisa di samping gambar)
st.set_page_config(page_title="Petal & Co. - Toko Bunga", layout="wide")

# Mengambil lokasi folder tempat script utama.py berada
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# --- 1. MENAMPILKAN BANNER SECARA OTOMATIS ---
banner_path = None
for file_di_folder in os.listdir(BASE_DIR):
    if 'banner' in file_di_folder.lower():
        banner_path = os.path.join(BASE_DIR, file_di_folder)
        break

if banner_path and os.path.exists(banner_path):
    st.image(banner_path, use_container_width=True)

# Menampilkan nama toko saja
st.title("💐 Petal & Co.")
st.divider()

# --- 2. MEMBACA DATABASE DENGAN PEMBERSIH TANDA PETIK ---
csv_path = os.path.join(BASE_DIR, "data_bunga.csv")

if os.path.exists(csv_path):
    try:
        # Membaca file secara mentah untuk membuang tanda petik dua bawaan Excel
        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            lines = f.readlines()
        
        # Bersihkan tanda petik dua di awal dan akhir setiap baris data
        cleaned_lines = [line.strip().strip('"') for line in lines]
        
        # Memecah data berdasarkan tanda titik koma (;)
        data = [line.split(';') for line in cleaned_lines if line]
        
        # Mengubah data mentah menjadi tabel yang rapi (DataFrame)
        headers = data[0]
        rows = data[1:]
        df = pd.DataFrame(rows, columns=headers)
        
        # Membersihkan spasi gaib pada nama kolom dan isinya
        df.columns = df.columns.str.strip()
        for col in df.columns:
            df[col] = df[col].str.strip()

        # Mengambil daftar kategori unik (mawar, lily, tulip)
        daftar_kategori = df['kategori'].unique()

        for kat in daftar_kategori:
            st.header(f"✨ Kategori {str(kat).capitalize()}")
            data_per_kat = df[df['kategori'] == kat]

            # Membuat grid layout 2 kolom ke samping
            cols = st.columns(2)

            for index, row in data_per_kat.reset_index().iterrows():
                nama_foto_csv = str(row['foto'])
                nama_file_saja = nama_foto_csv.split('.')[0].lower()
                
                # Sistem pencarian gambar pintar di folder
                path_foto_asli = None
                for file_di_folder in os.listdir(BASE_DIR):
                    if file_di_folder.lower().startswith(nama_file_saja):
                        path_foto_asli = os.path.join(BASE_DIR, file_di_folder)
                        break

                with cols[index % 2]:
                    # Kolom internal: Gambar di kiri (sub_col1), Teks/Detail di kanan (sub_col2)
                    sub_col1, sub_col2 = st.columns([1.2, 1.5])
                    
                    with sub_col1:
                        if path_foto_asli and os.path.exists(path_foto_asli):
                            st.image(path_foto_asli, use_container_width=True)
                        else:
                            st.warning(f"Foto '{nama_foto_csv}' tidak ditemukan")
                            
                    with sub_col2:
                        st.subheader(row['nama'])
                        
                        # Menampilkan deskripsi dari file CSV
                        if 'deskripsi' in df.columns and row['deskripsi']:
                            st.caption(str(row['deskripsi']))
                        
                        # Format tampilan angka harga menjadi Rupiah rapi
                        try:
                            harga_bersih = int(str(row['harga']).replace('.', '').replace(',', ''))
                            harga_rupiah = f"Rp {harga_bersih:,}".replace(",", ".")
                        except:
                            harga_rupiah = f"Rp {row['harga']}"

                        st.markdown(f"### **{harga_rupiah}**")
                        st.markdown(f"**Stok Tersedia:** {row['stok']} pcs")
                    st.write("") 
            st.divider()

    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca data: {e}")
else:
    st.error("File 'data_bunga.csv' tidak ditemukan!")

# --- 3. BAGIAN ALAMAT & INSTAGRAM (FOOTER) ---
st.write("") 
st.write("")

st.subheader("📸 Hubungi Petal & Co.")
col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown("""
    **Alamat Workshop / Galeri:** NgaYogyakarta City, Indonesia.
    """)

with col_info2:
    username_ig = "peta1.nco"
    link_instagram = f"https://ig.me/m/{username_ig}"

    st.markdown(f"**Instagram Resmi:** `@peta1.nco`")
    st.link_button("📸 Kirim DM via Instagram (Klik di Sini)", link_instagram)
    st.caption("© 2026 Petal & Co. Premium Florist - Semua Hak Dilindungi")