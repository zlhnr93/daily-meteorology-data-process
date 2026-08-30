import pytest
from etl_weather import fetch_weather_data, transform_weather_data

def test_api_connection_and_schema():
    """1. TEST: Dış API erişilebilir mi ve beklenen şemada veri dönüyor mu?"""
    df = fetch_weather_data()
    
    # Şema Kontrolü (Column Assertion)
    expected_columns = ['datetime', 'temperature', 'humidity']
    assert list(df.columns) == expected_columns, "API Şeması Değişmiş!"
    assert len(df) > 0, "API Boş Veri Döndürdü!"

def test_data_quality_rules():
    """2. TEST: Veri Kalitesi ve Gerçek Dünya Sınır Kontrolleri"""
    raw_df = fetch_weather_data()
    df = transform_weather_data(raw_df)

    # Kalite Kontrol 1: Hiç NULL (eksik) değer olmamalı
    assert df['temperature'].isnull().sum() == 0, "Sıcaklık verisinde NULL değerler var!"
    
    # Kalite Kontrol 2: Anomali Kontrolü (İstanbul için mantıksız sıcaklıklar)
    assert df['temperature'].min() > -50, "Aşırı düşük sıcaklık anomalisi (Fiziksel olarak imkansız)!"
    assert df['temperature'].max() < 60, "Aşırı yüksek sıcaklık anomalisi!"
    
    # Kalite Kontrol 3: Nem oranı 0-100 arasında olmalı
    assert (df['humidity'] >= 0).all() and (df['humidity'] <= 100).all(), "Nem oranı %0-%100 sınırları dışında!"