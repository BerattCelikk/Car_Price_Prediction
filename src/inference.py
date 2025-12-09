import pandas as pd
import numpy as np
import joblib
import os

# Dosya yollarını dinamik olarak bul (Hata riskini sıfırlar)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, '../models/rf_model.pkl')
FEATURES_PATH = os.path.join(BASE_DIR, '../models/model_features.pkl')

def predict_price(input_data):
    """
    Kullanıcıdan gelen sözlük (dict) formatındaki veriyi alır,
    işler ve fiyat tahmini döner.
    """
    
    # 1. Modeli ve Özellik Listesini Yükle
    try:
        model = joblib.load(MODEL_PATH)
        model_features = joblib.load(FEATURES_PATH)
    except FileNotFoundError:
        return "HATA: Model dosyaları bulunamadı! Lütfen önce eğitimi tamamlayın."

    # 2. Veriyi DataFrame'e Çevir
    df = pd.DataFrame([input_data])
    
    # --- FEATURE ENGINEERING (Eğitimdeki mantığın AYNISI olmalı) ---
    
    # Araç Yaşı Hesabı (Referans: 2020)
    # Eğer kullanıcı yıl girdiyse hesapla
    if 'year' in df.columns:
        df['vehicle_age'] = 2020 - df['year']
        df = df.drop('year', axis=1)
    
    # Miles Per Year Hesabı
    df['miles_per_year'] = df['mileage'] / (df['vehicle_age'] + 0.1)
    
    # 3. Encoding (Kritik Nokta)
    # pd.get_dummies sadece gelen veriyi çevirir. 
    # Mesela sadece 'Audi' gelirse, 'BMW' sütunu oluşmaz.
    df_encoded = pd.get_dummies(df)
    
    # 4. Sütun Eşitleme (Reindexing)
    # Eğitimdeki sütun sırasını birebir uygula. Eksik sütunları 0 ile doldur.
    df_final = df_encoded.reindex(columns=model_features, fill_value=0)
    
    # 5. Tahmin
    prediction = model.predict(df_final)
    
    return np.round(prediction[0], 2)

# --- TEST BLOĞU (Terminalden çalıştırınca burası çalışır) ---
if __name__ == "__main__":
    print("Test verisi hazırlanıyor...")
    
    # Örnek: 2019 Model, Dizel, Manuel Audi A3
    sample_car = {
        'year': 2019,
        'mileage': 5000,
        'tax': 145,
        'mpg': 55.4,
        'engineSize': 1.6,
        'make': 'audi',
        'transmission': 'Manual',
        'fuelType': 'Diesel'
    }
    
    print(f"Gelen Araç Bilgisi: {sample_car}")
    
    fiyat = predict_price(sample_car)
    
    print("-" * 30)
    print(f"🚗 TAHMİNİ FİYAT: £{fiyat}")
    print("-" * 30)