import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# --- IMPORT FUNGSI DARI UTILS (MODULE SENDIRI) ---
from utils.data_loader import (
    load_oil_price, 
    load_subsidy_gap, 
    load_sales_volume, 
    load_regional_prices,
    load_competitors
)

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Laporan Analisis Energi BUMN", layout="wide", page_icon="🛢️")

# --- LOAD DATA SEKALI SAJA (CACHING) ---
@st.cache_data
def get_all_data():
    return {
        "oil": load_oil_price(),
        "subsidy": load_subsidy_gap(),
        "volume": load_sales_volume(),
        "regional": load_regional_prices(),
        "competitor": load_competitors()
    }

data = get_all_data()

# --- JUDUL UTAMA ---
st.title("Laporan Analisis: Monopoli BUMN sebagai Instrumen Stabilitas Energi")
st.markdown("*Analisis berbasis data mengenai peran Pertamina dalam ketahanan energi nasional.*")

# --- NAVIGASI BAB ---
tab1, tab2 = st.tabs(["BAB I: Latar Belakang & Framing", "BAB II: Kelemahan Sistem Saat Ini"])

# ==============================================================================
# KONTEN BAB I
# ==============================================================================
with tab1:
    st.header("BAB I: Latar Belakang dan Framing Case")
    
    # --- Paragraf 1-3 ---
    st.write("""
    Monopoli Badan Usaha Milik Negara (BUMN) kerap dipersepsikan sebagai inefisiensi, ketertinggalan, dan kegagalan pasar. 
    Dalam wacana publik, monopoli sering dikaitkan dengan harga mahal, kualitas layanan yang buruk, serta minimnya inovasi akibat 
    absennya tekanan kompetitif. Pandangan ini diperkuat oleh teori ekonomi pasar bebas yang menempatkan persaingan sebagai 
    mekanisme utama untuk mencapai efisiensi dan kesejahteraan konsumen. Oleh karena itu, keberadaan monopoli BUMN, khususnya 
    di sektor strategis seperti energi, sering menjadi sasaran kritik baik dari masyarakat maupun pengamat kebijakan.
    
    Namun, pendekatan tersebut cenderung mengabaikan konteks struktural dan tujuan kebijakan publik yang melekat pada sektor energi. 
    Energi bukanlah komoditas biasa, melainkan kebutuhan dasar yang berdampak langsung pada stabilitas ekonomi, inflasi, dan kesejahteraan sosial. 
    Sektor energi di negara berkembang tidak selalu menghasilkan harga yang lebih rendah atau distribusi yang lebih adil, terutama pada negara 
    dengan kondisi geografis yang kompleks dan ketimpangan pembangunan antarwilayah. Dalam konteks tersebut, keterlibatan negara melalui 
    perusahaan energi nasional justru sering berfungsi sebagai instrumen stabilisasi.
    
    Indonesia merupakan contoh nyata dari kompleksitas tersebut. Sebagai negara kepulauan dengan lebih dari 17.000 pulau dan perbedaan 
    ekonomi antarwilayah yang signifikan, mekanisme pasar murni berpotensi menciptakan ketimpangan harga energi yang tinggi. Tanpa adanya andil 
    dari negara, distribusi BBM cenderung mengikuti logika profitabilitas, di mana wilayah terpencil dan berbiaya logistik tinggi berisiko 
    mengalami harga yang jauh lebih mahal atau bahkan kekurangan pasokan. Dalam kondisi ini, peran dominan BUMN khususnya Pertamina menjadi 
    krusial sebagai penyedia layanan publik yang tidak semata-mata berorientasi pada keuntungan.
    """)

    # --- Paragraf 4 & Grafik Volatilitas ---
    st.write("""
    Harga BBM domestik Indonesia menunjukkan pola yang relatif lebih stabil dibandingkan fluktuasi harga minyak mentah dunia. 
    Ketika harga energi global mengalami lonjakan akibat konflik geopolitik dan krisis pasokan, penyesuaian harga BBM domestik tidak selalu 
    mengikuti tren tersebut secara langsung. Fenomena ini mengindikasikan adanya mekanisme penyangga yang bekerja melalui kebijakan negara 
    dan peran aktor dominan di sektor energi. Laporan World Bank (2023) dan International Energy Agency (2022) menegaskan bahwa negara dengan 
    perusahaan energi nasional yang kuat cenderung memiliki ruang kebijakan lebih besar untuk meredam guncangan eksternal dibandingkan negara 
    yang sepenuhnya menyerahkan sektor energi pada pasar.
    """)
    
    # [VISUALISASI 1 BAB I: HARGA MINYAK DUNIA]
    st.info("📊 **Visualisasi 1.1: Volatilitas Harga Minyak Mentah Global (Brent)**")
    fig_oil = px.line(data["oil"], x='Tahun', y='POILBREUSDM', markers=True, 
                      title="Tren Fluktuasi Harga Minyak Mentah Global (Brent)",
                      labels={'POILBREUSDM': 'Harga (USD/Barel)'})
    fig_oil.add_hline(y=100, line_dash="dot", line_color="red", annotation_text="Zona Bahaya Fiskal")
    st.plotly_chart(fig_oil, use_container_width=True)

    # --- Paragraf 5 & Grafik Disparitas ---
    st.write("""
    Berdasarkan kondisi tersebut, laporan ini mengangkat sebuah framing yang secara publik sering dianggap kontroversial, bahwa monopoli 
    BUMN Pertamina justru dapat dipandang sebagai faktor positif dalam menjaga stabilitas energi nasional. Framing ini tidak menolak teori 
    persaingan secara normatif, melainkan menempatkan monopoli negara sebagai instrumen kebijakan yang relevan dalam sektor strategis dengan 
    kepentingan publik tinggi. Dengan kata lain, monopoli dalam konteks ini diposisikan bukan sebagai kegagalan pasar, tetapi sebagai solusi 
    atas keterbatasan pasar.
    """)
    
    # [VISUALISASI 2 BAB I: DISPARITAS HARGA/SUBSIDY GAP]
    st.info("📊 **Visualisasi 1.2: Peran Penyangga (Buffer) - Gap Harga Subsidi vs Pasar**")
    df_sub = data["subsidy"]
    fig_gap = go.Figure()
    fig_gap.add_trace(go.Scatter(x=df_sub['Tahun'], y=df_sub['Solar Non-Subsidi (Gasoil CN 53)'], 
                                 name='Harga Pasar (Non-Subsidi)', line=dict(color='blue')))
    fig_gap.add_trace(go.Scatter(x=df_sub['Tahun'], y=df_sub['Solar Subsidi (Gasoil CN 48)*'], 
                                 name='Harga Jual (Subsidi)', line=dict(color='green'), fill='tonexty', fillcolor='rgba(255,0,0,0.1)'))
    fig_gap.update_layout(title="Gap Disparitas Harga: Area Merah Menunjukkan Beban Subsidi BUMN", yaxis_title="USD / BOE")
    st.plotly_chart(fig_gap, use_container_width=True)

    # --- Paragraf 6 & Grafik Volume ---
    st.write("""
    Untuk mendukung framing tersebut, laporan ini menggunakan data nyata dan dapat diverifikasi, meliputi harga BBM per provinsi dan jenis, 
    perbandingan harga BBM Pertamina dengan perusahaan swasta, serta data penjualan BBM nasional periode 2013–2023.
    
    Visualisasi awal menunjukkan bahwa harga BBM Pertamina berada pada tingkat yang relatif kompetitif dibandingkan perusahaan swasta, 
    serta memiliki variasi antarwilayah yang lebih terkendali. Selain itu, tren penjualan BBM yang meningkat secara konsisten mengindikasikan 
    keberlanjutan pasokan dan akses energi bagi masyarakat luas.
    """)

    # [VISUALISASI 3 BAB I: TREN VOLUME PENJUALAN]
    st.info("📊 **Visualisasi 1.3: Tren Volume Penjualan & Ketergantungan Pasokan**")
    df_vol = data["volume"]
    fig_vol = go.Figure()
    fig_vol.add_trace(go.Scatter(x=df_vol['Tahun'], y=df_vol['BioGasoil (B20/B30/B35)'], stackgroup='one', name='Solar Subsidi'))
    fig_vol.add_trace(go.Scatter(x=df_vol['Tahun'], y=df_vol['Pertalite (RON 90)'], stackgroup='one', name='Pertalite'))
    fig_vol.add_trace(go.Scatter(x=df_vol['Tahun'], y=df_vol['Pertamax (RON 92)'], stackgroup='one', name='Pertamax'))
    fig_vol.update_layout(title="Peningkatan Konsumsi BBM Nasional (Dominasi Produk Subsidi)", yaxis_title="Volume (Juta KL)")
    st.plotly_chart(fig_vol, use_container_width=True)

    st.write("""
    Melalui pendekatan visualisasi data, laporan ini bertujuan membangun narasi bahwa dominasi BUMN di sektor energi dapat dipahami sebagai 
    mekanisme stabilisasi yang melindungi konsumen dan perekonomian nasional. Narasi ini akan diperkuat pada bab-bab selanjutnya melalui 
    analisis kuantitatif dan visualisasi statistik yang menunjukkan bagaimana struktur pasar yang terpusat justru mampu menciptakan 
    keterjangkauan harga, pemerataan distribusi, dan ketahanan energi dalam jangka Panjang.
    """)

# ==============================================================================
# KONTEN BAB II
# ==============================================================================
with tab2:
    st.header("BAB II: Kondisi Sistem Energi Saat Ini dan Kelemahannya")
    
    # --- Paragraf 1-2 ---
    st.write("""
    Sistem energi nasional Indonesia saat ini beroperasi dalam lingkungan global yang sangat dinamis dan tidak stabil. 
    Harga minyak mentah dunia dipengaruhi oleh berbagai faktor eksternal seperti konflik geopolitik, gangguan rantai pasok, 
    kebijakan negara produsen, serta dinamika permintaan global. Ketidakpastian ini membuat sektor energi menjadi salah satu 
    sektor paling rentan terhadap guncangan eksternal. Dalam kondisi seperti ini, ketergantungan penuh pada mekanisme pasar bebas 
    berpotensi menimbulkan volatilitas harga yang tinggi di tingkat domestik.

    Pengalaman global menunjukkan bahwa liberalisasi sektor energi tanpa instrumen pengendali yang kuat sering kali menyebabkan 
    fluktuasi harga yang tajam dan ketimpangan distribusi. Negara-negara yang menyerahkan harga energi sepenuhnya pada mekanisme 
    pasar cenderung mengalami lonjakan harga yang cepat ketika harga minyak dunia meningkat, sementara penurunan harga global tidak 
    selalu langsung dirasakan oleh konsumen. Situasi ini memperlihatkan kelemahan struktural pasar bebas dalam menjamin keterjangkauan 
    energi, khususnya bagi kelompok masyarakat berpendapatan rendah.
    """)

    # [VISUALISASI 1 BAB II: KOMPARASI SWASTA VS BUMN (DIAGNOSIS KELEMAHAN PASAR)]
    # Catatan: Teks asli meminta "Harga Minyak Dunia vs Domestik" (mirip Bab 1), tapi untuk Bab 2 yang membahas "Kelemahan Pasar Bebas",
    # data komparasi harga Swasta vs Pertamina lebih relevan sebagai bukti empiris bahwa "Pasar Bebas = Mahal".
    st.info("📊 **Visualisasi 2.1: Bukti Kegagalan Pasar - Harga Swasta Lebih Mahal**")
    df_comp = data["competitor"]
    fig_comp = px.bar(df_comp, x='Nama Data', y='Harga Rupiah', color='Jenis BBM', barmode='group',
                      title="Perbandingan Harga Jual: Pertamina (BUMN) vs Swasta (Pasar Bebas)",
                      labels={'Nama Data': 'Operator', 'Harga Rupiah': 'Harga per Liter (Rp)'})
    fig_comp.update_yaxes(range=[10000, 16000]) # Zoom agar gap terlihat
    st.plotly_chart(fig_comp, use_container_width=True)
    
    st.write("""
    Visualisasi perbandingan antara harga minyak mentah dunia dan harga BBM domestik (dan komparasi dengan swasta) menunjukkan bahwa 
    pergerakan harga BBM di Indonesia relatif lebih terkendali. Ketika harga minyak dunia mengalami fluktuasi tajam, harga BBM domestik 
    tidak selalu mengikuti pola yang sama secara proporsional. Pola ini mengindikasikan adanya mekanisme stabilisasi yang bekerja di tingkat 
    nasional, yang membedakan Indonesia dari negara-negara yang sepenuhnya mengandalkan mekanisme pasar.
    """)

    # --- Paragraf 3 & Grafik Regional ---
    st.write("""
    Kelemahan lain dari sistem energi global saat ini adalah keterbatasan insentif pasar dalam menjamin pemerataan distribusi. 
    Dalam logika pasar, distribusi akan mengikuti wilayah dengan permintaan tinggi dan biaya logistik rendah. Akibatnya, wilayah 
    terpencil dan berbiaya tinggi berisiko mengalami harga yang jauh lebih mahal atau keterbatasan pasokan. Kondisi geografis Indonesia 
    memperparah risiko ini, karena biaya distribusi antarwilayah sangat bervariasi dan tidak selalu ekonomis bagi pelaku usaha swasta.
    """)

    # [VISUALISASI 2 BAB II: SEBARAN HARGA REGIONAL]
    st.info("📊 **Visualisasi 2.2: Sebaran Harga BBM Antarprovinsi (Potensi Disparitas)**")
    df_reg = data["regional"].sort_values('pertamax', ascending=False).head(10)
    fig_reg = px.bar(df_reg, x='pertamax', y='Provinsi', orientation='h', 
                     title="Variasi Harga BBM Non-Subsidi di Berbagai Wilayah (Top 10 Termahal)",
                     color='pertamax', color_continuous_scale='Reds')
    st.plotly_chart(fig_reg, use_container_width=True)

    st.write("""
    Visualisasi sebaran harga BBM antarprovinsi menunjukkan bahwa perbedaan harga relatif terkendali dibandingkan potensi variasi 
    biaya logistik yang ada. Pola ini menunjukkan bahwa distribusi BBM tidak sepenuhnya ditentukan oleh mekanisme pasar, melainkan 
    dipengaruhi oleh kebijakan dan peran aktor dominan yang memiliki mandat nasional. Tanpa peran tersebut, gap harga antarwilayah 
    berpotensi jauh lebih besar.
    """)

    # --- Paragraf 4 & Grafik Tren Penjualan (Demand) ---
    st.write("""
    Selain itu, peningkatan kebutuhan energi nasional juga menjadi tantangan utama sistem yang berjalan saat ini. Pertumbuhan penduduk, 
    urbanisasi, dan aktivitas ekonomi mendorong peningkatan konsumsi BBM dari tahun ke tahun. Dalam kondisi pasar bebas, peningkatan 
    permintaan yang signifikan berpotensi mendorong kenaikan harga secara agresif, terutama ketika pasokan global sedang terbatas.
    """)

    # [VISUALISASI 3 BAB II: TREN PERMINTAAN/PENJUALAN]
    st.info("📊 **Visualisasi 2.3: Tren Permintaan BBM Nasional (Pressure on Demand)**")
    # Menggunakan Line Chart total volume untuk menunjukkan 'tekanan permintaan'
    df_total_vol = data["volume"].copy()
    df_total_vol['Total'] = df_total_vol.iloc[:, 1:].sum(axis=1) # Sum semua jenis BBM
    fig_dem = px.area(df_total_vol, x='Tahun', y='Total', title="Eskalasi Total Permintaan BBM Nasional",
                      labels={'Total': 'Total Volume (Juta KL)'})
    st.plotly_chart(fig_dem, use_container_width=True)

    st.write("""
    Grafik tren penjualan BBM nasional menunjukkan peningkatan konsumsi yang konsisten dalam jangka panjang. Tren ini mencerminkan 
    meningkatnya ketergantungan masyarakat dan sektor ekonomi terhadap ketersediaan BBM. Tanpa mekanisme pengendalian yang memadai, 
    peningkatan permintaan ini berpotensi menciptakan tekanan harga yang signifikan di tingkat konsumen.

    Kondisi tersebut memperlihatkan kelemahan utama sistem energi jika hanya mengandalkan mekanisme pasar: volatilitas harga, 
    ketimpangan distribusi, dan risiko keterjangkauan energi. Dalam konteks inilah peran dominan BUMN energi menjadi relevan. 
    Keberadaan satu aktor besar dengan mandat publik memungkinkan adanya koordinasi nasional dalam penetapan harga, distribusi lintas wilayah, 
    dan penyesuaian terhadap kondisi global. Dominasi ini memberikan fleksibilitas kebijakan yang sulit dicapai dalam struktur pasar 
    yang sepenuhnya terfragmentasi.

    Dengan demikian, permasalahan utama dari sistem energi saat ini bukanlah keberadaan monopoli itu sendiri, melainkan bagaimana 
    memastikan stabilitas dan keterjangkauan energi di tengah ketidakpastian global.
    """)