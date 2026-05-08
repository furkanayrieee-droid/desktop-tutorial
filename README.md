# Engelleri Aşan Görüş: Akıllı Gözlük Tasarımı 👓🔊

Bu proje, görme engelli bireyler için Python ve OpenCV kullanılarak geliştirilmiş, yüz tanıma ve sesli geri bildirim özelliklerine sahip bir asistan sistemidir.

## 🛠 Kullanılan Teknolojiler
* **Python** (Temel Programlama)
* **OpenCV** (Yüz Tanıma ve Görüntü İşleme)
* **gTTS (Google Text-to-Speech)** (Sesli Geri Bildirim)

## 📂 Dosya Yapısı
* `model_egitimi.py`: Yüz tanıma modelinin eğitilmesini sağlar.
* `yuz_tanima.py`: Standart yüz tanıma algoritmasını çalıştırır.
* `sesli_yuz_tanima.py`: Tanınan kişileri gTTS aracılığıyla sesli olarak kullanıcıya bildirir.

## 🚀 Kurulum
Gerekli kütüphaneleri yüklemek için:
```bash
pip install opencv-python gtts pygame
