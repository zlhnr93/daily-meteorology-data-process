import requests
import pandas as pd

def fetch_weather_data():
    # Open-Meteo Public API (Istanbul koordinatları)
    url = "https://api.open-meteo.com/v1/forecast?latitude=41.0082&longitude=28.9784&hourly=temperature_2m,relative_humidity_2m"
    response = requests.get(url, timeout=10)
    
    # 1. Baglanti ve HTTP Statu Kontrolu
    if response.status_code != 200:
        raise ConnectionError(f"API Bağlantı Hatası! Kod: {response.status_code}")
        
    data = response.json()
    
    # JSON'dan DataFrame'e dönüştürme (Extract & Transform)
    df = pd.DataFrame({
        'datetime': data['hourly']['time'],
        'temperature': data['hourly']['temperature_2m'],
        'humidity': data['hourly']['relative_humidity_2m']
    })
    
    return df

    print(df.head())

def transform_weather_data(df):
    # İş Kuralı: Tarih sütununu datetime tipine çevir ve ekstra kolon ekle
    df['datetime'] = pd.to_datetime(df['datetime'])
    df['is_freezing'] = df['temperature'] < 0
    return df

if __name__ == "__main__":
    raw_df = fetch_weather_data()
    clean_df = transform_weather_data(raw_df)
    print(f"Başarıyla {len(clean_df)} satır veri çekildi ve işlendi.")