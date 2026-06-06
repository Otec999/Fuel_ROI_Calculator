#!/usr/bin/env python3
"""
Fuel_ROI_Calculator — CLI tool to calculate ROI & payback period
for converting high-displacement vehicles to alternative fuels
(LPG/CNG) in Baku, Azerbaijan.
"""

import io
import sys

# Force UTF-8 output on Windows terminals
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from dataclasses import dataclass, field
from typing import Optional
from enum import Enum

import rich
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, FloatPrompt, IntPrompt, Confirm
from rich.layout import Layout
from rich.align import Align
from rich.text import Text
from rich.style import Style
from rich import box

# ---------------------------------------------------------------------------
# Constants & domain types
# ---------------------------------------------------------------------------

class FuelType(str, Enum):
    PETROL = "Benzin"
    PROPAN = "Propan (LPG)"
    METAN = "Metan (CNG)"

# Realistic Baku-traffic blended consumption (L / 100 km) for the example
# vehicle — a 4.7 L V8 Jeep Grand Cherokee & a 2.3 L Mercedes W210.
# Defaults are deliberately pessimistic (heavy traffic, AC always on).

DEFAULT_CONSUMPTION_L_PER_100KM: float = 18.0       # blended city/highway
DEFAULT_PETROL_PRICE_AZN: float = 1.20               # AZN / L
DEFAULT_PROPAN_PRICE_AZN: float = 0.55               # AZN / L
DEFAULT_METAN_PRICE_AZN: float = 0.90                # AZN / m³ (CNG)
DEFAULT_ANNUAL_MILEAGE_KM: int = 25_000

# Realistic installed-system costs in Baku (AZN)
PROPAN_KIT_COST_AZN: float = 800.0                   # 4th gen LPG
METAN_KIT_COST_AZN: float = 1_500.0                  # CNG kit + balloon inspection

# ---------------------------------------------------------------------------
# Core calculation model
# ---------------------------------------------------------------------------

@dataclass
class VehicleProfile:
    """Fuel consumption & price parameters for one vehicle."""
    name: str = "Jeep Grand Cherokee 4.7L V8"
    petrol_consumption: float = DEFAULT_CONSUMPTION_L_PER_100KM
    petrol_price: float = DEFAULT_PETROL_PRICE_AZN
    annual_mileage_km: int = DEFAULT_ANNUAL_MILEAGE_KM

    # Alternative fuel settings
    alt_fuel: FuelType = FuelType.PROPAN
    alt_price: float = DEFAULT_PROPAN_PRICE_AZN
    alt_consumption_factor: float = 1.15              # LPG ~15 % more volume
    kit_cost: float = PROPAN_KIT_COST_AZN

    # --- derived (computed once) ---
    monthly_expenses: dict = field(default_factory=dict)
    yearly_expenses: dict = field(default_factory=dict)
    monthly_saving_azn: float = 0.0
    yearly_saving_azn: float = 0.0
    payback_months: float = 0.0
    roi_percent: float = 0.0

    def __post_init__(self):
        self._compute()

    # ------------------------------------------------------------------
    def _compute(self) -> None:
        """Run all calculations."""
        km_per_month = self.annual_mileage_km / 12.0

        # --- Monthly fuel cost on petrol ---
        petrol_l_per_month = km_per_month * self.petrol_consumption / 100.0
        petrol_monthly = petrol_l_per_month * self.petrol_price

        # --- Monthly fuel cost on alternative ---
        alt_l_per_month = petrol_l_per_month * self.alt_consumption_factor
        alt_monthly = alt_l_per_month * self.alt_price

        self.monthly_expenses = {
            FuelType.PETROL.value: round(petrol_monthly, 2),
            self.alt_fuel.value: round(alt_monthly, 2),
        }
        self.yearly_expenses = {
            FuelType.PETROL.value: round(petrol_monthly * 12, 2),
            self.alt_fuel.value: round(alt_monthly * 12, 2),
        }

        self.monthly_saving_azn = round(petrol_monthly - alt_monthly, 2)
        self.yearly_saving_azn = round((petrol_monthly - alt_monthly) * 12, 2)

        # Payback period (months)
        if self.monthly_saving_azn > 0:
            self.payback_months = round(self.kit_cost / self.monthly_saving_azn, 1)
        else:
            self.payback_months = float("inf")

        # ROI = (yearly saving / kit cost) * 100
        if self.kit_cost > 0:
            roi_raw = (self.yearly_saving_azn / self.kit_cost) * 100.0
            self.roi_percent = round(roi_raw, 1)
        else:
            self.roi_percent = 0.0


# ---------------------------------------------------------------------------
# Presentation layer (rich)
# ---------------------------------------------------------------------------

console = Console()


def print_header() -> None:
    """Render the tool banner."""
    title = Text()
    title.append("Fuel ROI Calculator", style="bold cyan")
    title.append("\n  ROI & Payback — Propane / Methane Conversion", style="dim white")
    panel = Panel(
        Align.center(title),
        box=box.DOUBLE_EDGE,
        border_style="bright_yellow",
        padding=(1, 2),
    )
    console.print(panel)
    console.print()


def build_results_table(profile: VehicleProfile) -> Table:
    """Create a rich Table showing the full analysis."""
    tbl = Table(
        title=f"[bold cyan]>>  {profile.name}  <<[/]",
        box=box.ROUNDED,
        border_style="blue",
        title_style="bold",
    )
    tbl.add_column("Metric", style="bold white", no_wrap=True)
    tbl.add_column("Value", justify="right", style="green")

    tbl.add_row("Petrol consumption", f"{profile.petrol_consumption} L/100 km")
    tbl.add_row("Annual mileage", f"{profile.annual_mileage_km:,} km")
    tbl.add_row("Alt. fuel", profile.alt_fuel.value)
    tbl.add_row("Kit cost", f"₼ {profile.kit_cost:,.2f}")
    tbl.add_row("")
    tbl.add_row(
        "[yellow]Monthly expenses[/]",
        f"[yellow]₼ {profile.monthly_expenses[FuelType.PETROL.value]:,.2f}  →  ₼ {profile.monthly_expenses[profile.alt_fuel.value]:,.2f}[/]",
    )
    tbl.add_row(
        "[yellow]Yearly expenses[/]",
        f"[yellow]₼ {profile.yearly_expenses[FuelType.PETROL.value]:,.2f}  →  ₼ {profile.yearly_expenses[profile.alt_fuel.value]:,.2f}[/]",
    )
    tbl.add_row("")
    tbl.add_row(
        "[bold]Monthly saving[/]",
        f"[bold cyan]₼ {profile.monthly_saving_azn:,.2f}[/]",
    )
    tbl.add_row(
        "[bold]Yearly saving[/]",
        f"[bold cyan]₼ {profile.yearly_saving_azn:,.2f}[/]",
    )

    # Payback period
    if profile.payback_months == float("inf"):
        payback_str = "[red]Unprofitable — no savings[/]"
    else:
        years_part = int(profile.payback_months // 12)
        months_part = int(round(profile.payback_months % 12))
        if years_part > 0:
            payback_str = f"[green]{years_part} year{'s' if years_part > 1 else ''} {months_part} months[/]"
        else:
            payback_str = f"[green]{months_part} months[/]"

    tbl.add_row("[bold]Payback period[/]", payback_str)
    tbl.add_row("[bold]ROI (annual)[/]", f"[bold magenta]{profile.roi_percent:.1f} %[/]")
    return tbl


def print_results(profile: VehicleProfile) -> None:
    """Print the full result panel to the console."""
    tbl = build_results_table(profile)
    console.print(tbl)

    # Summary quote
    if profile.payback_months != float("inf") and profile.payback_months < 36:
        msg = (
            f"[bold green]++  Otlichnaya okupaemost! "
            f"Ustanovka okupitsya za {profile.payback_months:.1f} mes. "
            f"Godovaya ekonomiya: {profile.yearly_saving_azn:,.2f} AZN[/]"
        )
    elif profile.payback_months != float("inf"):
        msg = (
            f"[bold yellow]!!  Ustanovka okupitsya za {profile.payback_months:.1f} mes. "
            f"Godovaya ekonomiya: {profile.yearly_saving_azn:,.2f} AZN[/]"
        )
    else:
        msg = "[bold red]XX Ustanovka ne okupaetsya -- zatraty na GBO vyshe ekonomii.[/]"

    console.print(Panel(msg, border_style="bright_green", box=box.SQUARE))
    console.print()


# ---------------------------------------------------------------------------
# Interactive mode
# ---------------------------------------------------------------------------

def interactive_session() -> None:
    """Walk the user through input prompts."""
    print_header()
    console.print("[bold]Interactive mode[/] — press [dim]Enter[/] to keep defaults.\n")

    name = Prompt.ask("Vehicle name", default="Jeep Grand Cherokee 4.7L V8")

    cons = FloatPrompt.ask(
        "Petrol consumption (L/100 km)",
        default=DEFAULT_CONSUMPTION_L_PER_100KM,
    )
    petrol_price = FloatPrompt.ask(
        "Petrol price (AZN / L)",
        default=DEFAULT_PETROL_PRICE_AZN,
    )
    mileage = IntPrompt.ask(
        "Annual mileage (km)",
        default=DEFAULT_ANNUAL_MILEAGE_KM,
    )

    fuel_choice = Prompt.ask(
        "Alternative fuel",
        choices=[f.value for f in FuelType],
        default=FuelType.PROPAN.value,
    )
    alt_fuel = FuelType.PROPAN if fuel_choice == FuelType.PROPAN.value else FuelType.METAN

    # Defaults per fuel type
    if alt_fuel == FuelType.PROPAN:
        alt_price = FloatPrompt.ask("Propan price (AZN / L)", default=DEFAULT_PROPAN_PRICE_AZN)
        factor = FloatPrompt.ask("Consumption factor (LPG ~1.15)", default=1.15)
        kit = FloatPrompt.ask("Kit cost (AZN)", default=PROPAN_KIT_COST_AZN)
    else:
        alt_price = FloatPrompt.ask("Metan price (AZN / m³)", default=DEFAULT_METAN_PRICE_AZN)
        factor = FloatPrompt.ask("Consumption factor (CNG ~1.05)", default=1.05)
        kit = FloatPrompt.ask("Kit cost (AZN)", default=METAN_KIT_COST_AZN)

    profile = VehicleProfile(
        name=name,
        petrol_consumption=cons,
        petrol_price=petrol_price,
        annual_mileage_km=mileage,
        alt_fuel=alt_fuel,
        alt_price=alt_price,
        alt_consumption_factor=factor,
        kit_cost=kit,
    )

    console.clear()
    print_header()
    print_results(profile)


def quick_demo() -> None:
    """Run with hard-coded defaults (useful for screenshots / testing)."""
    profile = VehicleProfile()
    print_header()
    print_results(profile)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    import sys

    args = [a.lower() for a in sys.argv[1:]]

    if "--demo" in args or "-d" in args:
        quick_demo()
    elif "--help" in args or "-h" in args:
        console.print(
            Panel(
                "[bold]Usage:[/]\n"
                "  python fuel_roi_calculator.py          → interactive mode\n"
                "  python fuel_roi_calculator.py --demo   → quick demo (defaults)\n"
                "  python fuel_roi_calculator.py --help   → this message",
                title="Fuel ROI Calculator",
                border_style="cyan",
            )
        )
    else:
        interactive_session()


if __name__ == "__main__":
    main()
