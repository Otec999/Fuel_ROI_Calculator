<img src="./assets/banner.svg" width="100%" alt="Fuel ROI">

[English](README.md) · [Русский](README_RU.md) · **Azərbaycan**

<img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
<img src="https://img.shields.io/badge/ROI-Calculator-brightgreen" alt="ROI Calculator">
<img src="https://img.shields.io/badge/AZN-Currency-orange" alt="AZN Currency">

# Yanacaq üzrə ROI kalkulyatoru ⛽ → 💰

**Böyük həcmli mühərriki olan avtomobilləri propana (LPG) və ya metana (CNG) keçirməyin ROI-si və dəqiq geri ödəmə müddəti.**

Bakı üçün hazırlanıb: real yanacaq qiymətləri, nəqliyyatın təsiri nəzərə alınmış sərfiyyat və yerli avadanlıq xərcləri.
Avtomobil sahibləri, avtopark idarəçiləri və avtomobil analitikləri üçün nəzərdə tutulub. Məqsəd LPG və ya CNG keçidinin maliyyə baxımından mənalı olub-olmadığını görməkdir.

---

## 🚗 İmkanlar

| İmkan | Təfərrüat |
|---------|---------|
| **Yanacaq növləri** | Benzin → Propan (LPG) və ya Metan (CNG) |
| **Standart avtomobil** | Jeep Grand Cherokee 4.7L V8 (Bakı tıxacında 18 L/100 km) |
| **Hesablamalar** | Aylıq və illik yanacaq xərci, qənaət, geri ödəmə müddəti, illik ROI |
| **Kənar hallar** | Sərfəli olmayan keçid, sıfıra bölmə və ifrat girişlər |
| **CLI rejimləri** | İnteraktiv (suallar) və demo (`--demo` bayrağı) |
| **Çıxış** | `rich` kitabxanası ilə səliqəli cədvəllər |
| **Klaviatura** | İnteraktiv rejimdə tam klaviatura naviqasiyası |

---

## 📊 Nümunə çıxış

```
┌─────────────────────────────────────────┐
│         Fuel ROI Calculator             │
│   ROI & Payback — Propane / Methane     │
└─────────────────────────────────────────┘

╭───────────────── Jeep Grand Cherokee 4.7L V8 ──────────────────╮
│ Metric                        Value                            │
│────────────────────────────────────────────────────────────────│
│ Petrol consumption           18.0 L/100 km                     │
│ Annual mileage               25,000 km                         │
│ Alt. fuel                   Propan (LPG)                       │
│ Kit cost                    ₼ 800.00                           │
│                                                               │
│ Monthly expenses            ₼ 450.00  →  ₼ 190.13              │
│ Yearly expenses             ₼ 5,400.00 →  ₼ 2,281.50           │
│                                                               │
│ Monthly saving              ₼ 259.88                           │
│ Yearly saving               ₼ 3,118.50                         │
│ Payback period              3 months                           │
│ ROI (annual)                389.8 %                            │
╰────────────────────────────────────────────────────────────────╯

✅  Отличная окупаемость! Установка окупится за 3.1 мес. Годовая экономия: ₼ 3,118.50
```

---

## 📦 Quraşdırma

```bash
# 1. Clone
git clone https://github.com/YOUR_USERNAME/Fuel_ROI_Calculator.git
cd Fuel_ROI_Calculator

# 2. (Recommended) Create virtual environment
python -m venv venv
source venv/bin/activate    # Linux/macOS
venv\Scripts\activate       # Windows

# 3. Install dependencies
pip install rich
```

---

## 🚀 İstifadə

### İnteraktiv rejim (öz rəqəmləriniz üçün)

```bash
python fuel_roi_calculator.py
```

Proqram bunları soruşacaq:
- avtomobilin adı
- benzin sərfiyyatı (L/100 km)
- benzin qiyməti (AZN / L)
- illik yürüş (km)
- alternativ yanacaq seçimi
- həmin yanacağın qiyməti, sərfiyyat əmsalı və dəstin qiyməti

Standart dəyərləri saxlamaq üçün **Enter** basın. Onlar Bakı üçün real ssenarini əks etdirir.

### Sürətli demo

```bash
python fuel_roi_calculator.py --demo
```

Standart avtomobilin təhlilini dərhal göstərir.

### Kömək

```bash
python fuel_roi_calculator.py --help
```

---

## ⚙️ Necə hesablanır

1. **Aylıq yanacaq sərfiyyatı** `(annual_km / 12) * (consumption_L_per_100km / 100)` düsturu ilə alınır.
2. **Benzinin aylıq xərci** = litr × benzin qiyməti (AZN).
3. **Alternativ yanacağın aylıq xərci** = litr × consumption_factor × alternativ yanacağın qiyməti.
4. **Qənaət** = benzin xərci − alternativ yanacaq xərci (aylıq və illik).
5. **Geri ödəmə müddəti** (ay) = kit_cost / monthly_saving.
6. **ROI (%)** = (yearly_saving / kit_cost) × 100.

`VehicleProfile` dataclass-ı bütün hesablamanı `__post_init__` içində aparır, ona görə profil özünü yoxlayır və yenidən istifadə oluna bilir.

---

## 🔧 Texnoloji stek

| Texnologiya | Təyinat |
|------------|---------|
| **Python 3.10+** | Əsas dil |
| **Dataclasses** | Dəyişməz, tiplənmiş parametr modeli |
| **Enum** | Tip-təhlükəsiz yanacaq seçimi |
| **rich** | Terminal cədvəlləri, panellər və üslub |
| **OOP** | Model və təqdimatın ayrılması |

---

## 🧪 Nəzərə alınan kənar hallar

- ❌ **Sıfır sərfiyyat** → təhlükəsiz bölmə
- ❌ **Sərfəli olmayan keçid** (alternativ yanacaq daha bahadır) → `Payback = ∞`, ROI = 0 %
- ❌ **İllik qənaət yoxdur** → ehtiyat nəticəyə keçid
- ❌ **Yanlış və ya ədədi olmayan giriş** → `rich.prompt` dəyər düzgün olana qədər yenidən soruşur

---

## 📁 Layihənin strukturu

```
Fuel_ROI_Calculator/
├── fuel_roi_calculator.py   ← Main script (model + CLI + presentation)
├── README.md                ← This file (GitHub portfolio)
└── for_gemini.txt           ← AI-assistant project summary
```

---

## 👨‍💻 Müəllif

Upwork və Python sifarişləri üçün portfel layihəsi kimi hazırlanıb.
Töhfələr açıqdır: fork, pull request və ya issue.

---

## 📄 Lisenziya

MIT — sərbəst istifadə edin, dəyişin və paylaşın.
