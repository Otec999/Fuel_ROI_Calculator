<img src="./assets/banner.svg" width="100%" alt="Fuel ROI">

**English** · [Русский](README_RU.md) · [Azərbaycan](README_AZ.md)

<img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
<img src="https://img.shields.io/badge/ROI-Calculator-brightgreen" alt="ROI Calculator">
<img src="https://img.shields.io/badge/AZN-Currency-orange" alt="AZN Currency">

# Fuel ROI Calculator ⛽ → 💰

**ROI and exact payback period for converting high-displacement vehicles to LPG (Propan) or CNG (Metan).**

Built for Baku, Azerbaijan — uses realistic fuel prices, traffic-blended consumption rates, and local equipment costs.  
Perfect for car owners, fleet managers, and automotive analysts evaluating whether an LPG/CNG conversion makes financial sense.

---

## 🚗 Features

| Feature | Details |
|---------|---------|
| **Fuel types** | Petrol → Propan (LPG) or Metan (CNG) |
| **Default vehicle** | Jeep Grand Cherokee 4.7L V8 (18 L/100 km in Baku traffic) |
| **Calculations** | Monthly / yearly fuel costs, savings, payback period, annual ROI |
| **Edge cases** | Handles unprofitable conversions, div-by-zero, and extreme inputs |
| **CLI modes** | Interactive (prompts) & demo (`--demo` flag) |
| **Output** | Beautiful tables via `rich` library |
| **Keyboard** | Full keyboard navigation in interactive mode |

---

## 📊 Sample Output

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

## 📦 Installation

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

## 🚀 Usage

### Interactive mode (recommended for custom inputs)

```bash
python fuel_roi_calculator.py
```

You will be prompted for:
- Vehicle name
- Petrol consumption (L/100 km)
- Petrol price (AZN / L)
- Annual mileage (km)
- Alternative fuel choice
- Fuel-specific price, consumption factor, and kit cost

Press **Enter** to accept defaults — they reflect a realistic Baku scenario.

### Quick demo

```bash
python fuel_roi_calculator.py --demo
```

Outputs the default vehicle analysis immediately.

### Help

```bash
python fuel_roi_calculator.py --help
```

---

## ⚙️ How It Works

1. **Monthly fuel consumption** is derived from `(annual_km / 12) * (consumption_L_per_100km / 100)`.
2. **Petrol monthly cost** = litres × petrol price (AZN).
3. **Alternative fuel monthly cost** = litres × consumption_factor × alt_fuel_price.
4. **Savings** = petrol cost − alt fuel cost (monthly & yearly).
5. **Payback period** (months) = kit_cost / monthly_saving.
6. **ROI (%)** = (yearly_saving / kit_cost) × 100.

The `VehicleProfile` dataclass does all computation in `__post_init__`, so it is self-validating and reusable.

---

## 🔧 Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.10+** | Core language |
| **Dataclasses** | Immutable, typed parameter model |
| **Enum** | Type-safe fuel selection |
| **rich** | Terminal tables, panels, styling |
| **OOP** | Clean separation of model / presentation |

---

## 🧪 Edge Cases Handled

- ❌ **Zero consumption** → safe division
- ❌ **Unprofitable conversion** (alt fuel more expensive) → `Payback = ∞`, ROI = 0 %
- ❌ **No yearly saving** → falls back gracefully
- ❌ **Invalid / non-numeric input** → `rich.prompt` loops until valid

---

## 📁 Project Structure

```
Fuel_ROI_Calculator/
├── fuel_roi_calculator.py   ← Main script (model + CLI + presentation)
├── README.md                ← This file (GitHub portfolio)
└── for_gemini.txt           ← AI-assistant project summary
```

---

## 👨‍💻 Author

Built as a portfolio project for Upwork / freelance Python roles.  
Open to contributions — fork, PR, or open an issue!

---

## 📄 License

MIT — use freely, modify, share.
