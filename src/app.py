import streamlit as st
import inference  # Kendi yazdığımız inference.py dosyasını çağırıyoruz

# --- SAYFA AYARLARI ---
st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# --- BAŞLIK VE GİRİŞ ---
st.title("🚗 Araç Fiyat Tahmin Sistemi")
st.markdown("Bu proje, makine öğrenmesi kullanarak **İkinci El Araç Fiyatlarını** tahmin eder.")
st.write("Lütfen aracın özelliklerini soldaki menüden seçiniz.")

# --- SIDEBAR (SOL MENÜ) ---
st.sidebar.header("Araç Özellikleri")

# Kullanıcıdan Girdi Alma
# Marka listesini veri setindeki dosya isimlerine göre belirledik
make = st.sidebar.selectbox("Marka (Make)", 
    ["audi", "bmw", "ford", "vw", "merc", "toyota", "skoda", "hyundi", "vauxhall"])

year = st.sidebar.number_input("Model Yılı", min_value=2000, max_value=2024, value=2019)

mileage = st.sidebar.number_input("Kilometre (Mileage)", min_value=0, max_value=300000, value=5000, step=1000)

transmission = st.sidebar.selectbox("Vites Tipi", ["Manual", "Automatic", "Semi-Auto", "Other"])

fuel_type = st.sidebar.selectbox("Yakıt Tipi", ["Diesel", "Petrol", "Hybrid", "Electric", "Other"])

engine_size = st.sidebar.number_input("Motor Hacmi (Lt)", min_value=0.0, max_value=8.0, value=1.6, step=0.1)

tax = st.sidebar.number_input("Vergi (Tax £)", min_value=0, value=145)
mpg = st.sidebar.number_input("Yakıt Tüketimi (MPG)", min_value=0.0, value=55.4)

# --- TAHMİN BUTONU ---
if st.button("Fiyatı Tahmin Et 🚀"):
    # Girdileri sözlük (dict) haline getir (inference.py böyle istiyor)
    input_data = {
        'year': year,
        'mileage': mileage,
        'tax': tax,
        'mpg': mpg,
        'engineSize': engine_size,
        'make': make,
        'transmission': transmission,
        'fuelType': fuel_type
    }
    
    # Tahmin fonksiyonunu çağır
    try:
        price = inference.predict_price(input_data)
        
        # Sonucu Göster
        st.success(f"Tahmini Piyasa Değeri:")
        st.metric(label="Fiyat (£)", value=f"£{price}")
        
        # Görsellik (Progress bar simülasyonu)
        st.balloons()
        
    except Exception as e:
        st.error(f"Bir hata oluştu: {e}")

# --- ALT BİLGİ ---
st.markdown("---")
st.caption("Geliştirici: Berat Erol Çelik | Veri Kaynağı: Kaggle UK Used Car Dataset")
