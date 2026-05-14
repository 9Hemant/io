from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List


@dataclass
class Item:
    name: str
    price: float


@dataclass
class BillLine:
    item: str
    qty: float
    price: float

    @property
    def amount(self) -> float:
        return self.qty * self.price


class KiranaBillingSoftware:
    def __init__(self) -> None:
        self.catalog: Dict[str, Item] = {}

    def add_item(self, name: str, price: float) -> None:
        self.catalog[name.lower()] = Item(name=name, price=price)

    def update_price(self, name: str, price: float) -> None:
        key = name.lower()
        if key not in self.catalog:
            raise ValueError(f"Item '{name}' not found in catalog")
        self.catalog[key].price = price

    def create_bill(self, purchases: Dict[str, float], gst_percent: float = 0.0) -> str:
        lines: List[BillLine] = []
        for item_name, qty in purchases.items():
            key = item_name.lower()
            if key not in self.catalog:
                raise ValueError(f"Item '{item_name}' not found in catalog")
            item = self.catalog[key]
            lines.append(BillLine(item=item.name, qty=qty, price=item.price))

        subtotal = sum(line.amount for line in lines)
        gst_amount = subtotal * (gst_percent / 100)
        grand_total = subtotal + gst_amount

        output = []
        output.append("=" * 48)
        output.append("             KIRANA STORE - CUSTOMER BILL")
        output.append("=" * 48)
        output.append(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        output.append("-" * 48)
        output.append(f"{'Item':<16}{'Qty':>8}{'Price':>10}{'Amount':>14}")
        output.append("-" * 48)

        for line in lines:
            output.append(f"{line.item:<16}{line.qty:>8.2f}{line.price:>10.2f}{line.amount:>14.2f}")

        output.append("-" * 48)
        output.append(f"{'Subtotal':>34}{subtotal:>14.2f}")
        output.append(f"{'GST':>23} ({gst_percent:.1f}%){gst_amount:>14.2f}")
        output.append(f"{'Grand Total':>34}{grand_total:>14.2f}")
        output.append("=" * 48)
        output.append("Thank you! Visit again.")
        output.append("=" * 48)

        return "\n".join(output)


def _demo() -> None:
    software = KiranaBillingSoftware()
    software.add_item("Rice", 62.0)
    software.add_item("Wheat Flour", 44.0)
    software.add_item("Sugar", 48.0)
    software.add_item("Milk", 30.0)

    purchases = {
        "Rice": 2,
        "Wheat Flour": 1.5,
        "Sugar": 1,
        "Milk": 2,
    }
    print(software.create_bill(purchases, gst_percent=5.0))


if __name__ == "__main__":
    _demo()
