# KARŞI-LAŞMA Dijital Dergi

Karşı-Laşma Dijital Dergi'nin web platformu. Dergiyi çevrimiçi olarak okuyabilir, yazılarına, haberlere ve ekip bilgilerine erişebilirsiniz.

## Özellikler

- 📖 İnteraktif dergi okuma deneyimi
- 🔊 Dergi sayfaları için seslendirme desteği
- 📰 Haber ve kategori yönetimi
- 👥 Ekip tanıtım sayfası

## Teknolojiler

- Python 3.x
- FastAPI
- Jinja2 (Template Engine)
- HTML/CSS/JavaScript
- JSON (Veri depolama)
- Uvicorn (ASGI Server)

## Kurulum

1. Bağımlılıkları yükle:

```bash
pip install -r requirements.txt
```

2. Uygulamayı çalıştır:

```bash
python run.py
```

Tarayıcında `http://localhost:3000` adresine git.

## Proje Yapısı

- `main.py` - Ana uygulama
- `funcs.py` - Yardımcı fonksiyonlar
- `run.py` - Sunucu başlatma
- `data/` - JSON veri dosyaları (haberler, dergiler, ekip, kategoriler)
- `templates/` - HTML şablonları
- `templates/static/` - CSS, JavaScript ve media dosyaları

## TODO

- [ ] Arama işlevi ekle
- [ ] Dinleme sayfası ekle
- [ ] Admin paneli ve doğrudan dergi yükleme özelliği ekle

## Lisans

Bu proje çift lisans sistemi kullanır:

- **Kod**: MIT Lisansı - Yazılım kodu özgür şekilde kullanılabilir
- **İçerik**: Tüm Hakları Saklıdır - Dergi içeriği (yazılar, resimler, ses dosyaları) telif hakkı ile korunmaktadır

Detaylar için [LICENSE](LICENSE) dosyasına bak.

## İletişim

Yazılım hakkında bilgi için eskiyeni ile iletişime geçebilir veya issues sayfası açabilirsiniz.

[eskiyeni@pamvestozel.club](mailto:eskiyeni@pamvestozel.club)

Dergi hakkında bilgi almak için Karşı-Laşma ekibi ile iletişime geçebilirsiniz.

[bilgi@karsi-lasma.pamvestozel.club](mailto:bilgi@karsi-lasma.pamvestozel.club)
