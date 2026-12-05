# PCEP Sınaq Mərkəzi

## 👉 [Saytı aç: mhmmdkbrov.github.io/pcep-sinaq](https://mhmmdkbrov.github.io/pcep-sinaq/)

PCEP (Certified Entry-Level Python Programmer) imtahanına hazırlıq üçün pulsuz, tək səhifəlik sayt. Azərbaycan dilində.

## Nə var

- **İmtahan simulyatoru** — PCEP-30-02 (30 sual, 40 dəq) və PCEP-30-03 (35 sual, 50 dəq). Taymer, sual işarələmə, təhvildən əvvəl yoxlama ekranı, 70% keçid həddi.
- **Məşq rejimi** — bölmə seçimi, hər cavabdan sonra dərhal izah.
- **31 günlük dərslər** — hər gün üçün ətraflı izah, kod nümunələri və günün kvizi.
- **400 sual** — rəqəmli suallar hər dəfə fərqli variantla gəlir.
- Bütün kod nəticələri Python-da işlədilərək yoxlanılıb.

## İstifadə

`index.html` faylını brauzerdə aç — quraşdırma və internet lazım deyil. İrəliləyiş yalnız istifadəçinin öz brauzerində saxlanır.

## Mənbədən qurmaq

```bash
cd src
pip install markdown
python3 build_data.py   # sualları və dərsləri yoxlayır, JSON yaradır
python3 build.py        # HTML-i yığır
```

Qeyd: bal hesablaması sadələşdirilib (hər sual bərabər çəkidə). Rəsmi imtahan deyil, OpenEDG / Python Institute ilə əlaqəsi yoxdur.
