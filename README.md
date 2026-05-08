# Smart-Vision-gTTS: Real-Time Obstacle Detection & Voice Feedback System 👓🔊

**"Engelleri Aşan Görüş: Akıllı Gözlük Tasarımı"**

Bu proje, görme engelli bireylerin çevresel farkındalığını artırmak amacıyla geliştirilmiş, **Raspberry Pi** tabanlı giyilebilir bir akıllı asistan sistemidir. Sistem, **OpenCV** ile çevredeki nesneleri gerçek zamanlı olarak analiz eder ve elde edilen verileri **gTTS (Google Text-to-Speech)** kütüphanesi kullanarak anında sesli bildirimlere dönüştürür.

## 🌟 Öne Çıkan Özellik: Sesli Rehberlik (gTTS Entegrasyonu)
Bu projeyi standart bir görüntü işleme çalışmasından ayıran en temel özellik, güçlü sesli geri bildirim mekanizmasıdır. 
* Kamera aracılığıyla alınan görsel veriler yapay zeka algoritmalarıyla işlenir.
* Tespit edilen engeller ve mesafe bilgileri anında metne dökülür.
* **gTTS** sayesinde bu metinler milisaniyeler içinde doğal bir insan sesine dönüştürülerek kulaklık üzerinden kullanıcıya iletilir.

## 🛠️ Kullanılan Teknolojiler ve Donanım
* **Yazılım Dili:** Python 3.x
* **Görüntü İşleme:** OpenCV (Computer Vision)
* **Ses Sentezi:** gTTS (Google Text-to-Speech)
* **Donanım:** 
  * Raspberry Pi (Merkezi İşlem Birimi)
  * Kamera Modülü (Görüntü Yakalama)
  * Ses Çıkış Birimi / Kulaklık (Geri Bildirim)

## 📋 Kurulum ve Gereksinimler

Projeyi yerel ortamınızda veya Raspberry Pi üzerinde çalıştırmak için aşağıdaki adımları izleyin:

1. Repoyu bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/KULLANICI_ADIN/smart-vision-gtts.git](https://github.com/KULLANICI_ADIN/smart-vision-gtts.git)
   cd smart-vision-gtts
