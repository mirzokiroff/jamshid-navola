# Jamshid & Navola — to'y taklifnomasi

O'zbek tilidagi bir sahifali veb-taklifnoma.
**Sana:** 07.09.2026, dushanba, 17:00 · **Manzil:** Chinoz shahri, Sher to'yxonasi

## Fayllar

| Fayl | Nima uchun |
|---|---|
| `taklifnoma.tpl.html` | Asosiy manba (shablon). Matn yoki dizaynni shu yerda o'zgartiring. |
| `build.py` | Shablondan ikkala variantni yig'adi. |
| `taklifnoma.html` | Bitta fayl — surat va musiqa ichiga joylangan. Internetsiz ham ochiladi, Telegramga fayl sifatida yuborsa bo'ladi. |
| `docs/` | Saytga joylash uchun: `index.html` + `assets/`. Tez ochiladi. |
| `photo.jpg`, `music.mp3` | Manba fayllar. |

## Qayta yig'ish

```
python build.py
```

## Joylashtirish

- **GitHub Pages:** https://mirzokiroff.github.io/jamshid-navola/ (`main` shoxi, `/docs`)
- **Netlify:** `netlify.toml` tayyor — reponi ulash kifoya, sozlash talab qilinmaydi.

Har ikkalasi ham `git push` dan keyin o'zi yangilanadi.

## Foydali

- Mehmon ismini muqovada ko'rsatish: havola oxiriga `?mehmon=Javohir%20aka` qo'shing.
- Musiqa: pastki o'ng burchakdagi tugma orqali o'chirib-yoqiladi.
- Ishtirokni tasdiqlash va tilaklar server talab qilmaydi — javob matni tayyorlanadi va
  Telegram/WhatsApp orqali to'y egalariga yuboriladi.
