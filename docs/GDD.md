# Zen Garden: Merge & Bloom - Game Design Document

## Core Loop

```
1. Merge bitkiler → Daha nadir bitkiler elde et
2. Bitkileri sat → Soft currency (su/güneş) kazan
3. Soft currency ile yeni tohum al → Daha fazla merge yap
4. Nadir bitkileri bahçeye yerleştir → XP kazan
5. Level atla → Yeni bitki tipleri aç
```

## Bitki Tiers

| Tier | İsim | Birleştirme | Değer |
|------|------|-------------|-------|
| 1 | Tohum | Başlangıç | 1 💧 |
| 2 | Fide | 2x Tohum | 3 💧 |
| 3 | Çiçek | 2x Fide | 8 💧 |
| 4 | Parlak Çiçek | 2x Çiçek | 20 💧 + 1 ☀️ |
| 5 | Nadir Çiçek | 2x Parlak Çiçek | 50 💧 + 3 ☀️ |
| 6 | Efsanevi Çiçek | 2x Nadir Çiçek | 150 💧 + 10 ☀️ + 1 💎 |

## Sosyal Özellikler

### Arkadaş Sistemi
- Kullanıcı adı ile arkadaş ekleme
- Arkadaş bahçesini ziyaret etme (read-only)
- Günlük hediye gönderme/limit: 5

### Hediyeler
- Su (5 💧)
- Gübre (merge hızlandırma)
- Tohum (rastgele tier 1-2)

## Monetizasyon

### IAP
- Starter Pack: $0.99 (100 💎 + 500 💧 + 200 ☀️)
- Gem Pack: $4.99 (500 💎)
- Remove Ads: $4.99

### Ads
- Rewarded: x2 income (30 sn video)
- Rewarded: Ekstra merge hamlesi
- Interstitial: Her 10 dk (opsiyonel)

## Retention Mekanikleri

- Daily rewards (7 günlük zincir)
- Sezonluk etkinlikler
- Haftalık takım yarışmaları
- Achievement sistemi

## Teknik Notlar

- Offline progress: 4 saat maksimum
- Sync: Her girişte sunucu ile senkronizasyon
- Bildirimler: Daily reminder, gift received, event start
