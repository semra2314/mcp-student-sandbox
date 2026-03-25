# MCP Student Sandbox

Bu repository CENG302 ödevi için oluşturulmuştur. İçinde dört test dosyası vardır:

- `spaghetti_logic.py`: Temiz kod ve modüler işlevlere dönüştürüldü.
- `failing_calculator.py`: `0` bölme hatasına dayanıklı hale getirildi.
- `secret_leak.py`: Sabit hard-code gizli anahtar kullanımından çevresel değişkene geçirildi.
- `mystery_module.py`: Quadratic kök hesaplama fonksiyonu daha temiz ve belgelemeli hale getirildi.

## Kullanım

```bash
python spaghetti_logic.py
python failing_calculator.py
AWS_SECRET_KEY=AKIA... python secret_leak.py
python mystery_module.py
```

## Değişiklikler

1. Fonksiyonel ayırıma geçildi (hesapla, biçimlendir, logla).
2. Hata durumları `failing_calculator` içinde `ValueError` ile yönetildi.
3. Gizli anahtar `os.getenv` ile alınıyor ve `check_for_hardcoded_secret` kontrolü eklendi.
4. Dokümantasyon ve örnek kullanım eklendi.
