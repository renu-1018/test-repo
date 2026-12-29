
import csv
import re
from pathlib import Path
from datetime import datetime
from collections import Counter

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "out"
OUT.mkdir(exist_ok=True)

HEADERS = {
    "web": ["order_id", "order_date", "sku", "qty",
            "unit_price_inr", "discount_inr", "city", "pay_mode"],
    "app": ["OrderID", "OrderDate", "SKU", "Qty",
            "UnitPrice", "Discount", "City", "PayMode"],
    "mkt": ["order_ref", "order_dt", "sku", "units",
            "price_inr", "disc_inr", "city", "payment"]
}

REASONS = [
    "HEADER_MISMATCH", "MISSING_KEY", "TEST_ORDER",
    "BAD_DATE", "BAD_MONEY", "BAD_QTY", "DUPLICATE"
]

SOURCE_ORDER = {"web": 0, "app": 1, "mkt": 2}


def clean_text(value):
    return str(value or "").strip()


def parse_date(value, source):
    formats = {
        "web": "%Y-%m-%d",
        "app": "%d/%m/%Y",
        "mkt": "%d-%b-%Y"
    }
    return datetime.strptime(clean_text(value), formats[source]).date().isoformat()


def parse_money(value, blank_zero=False):
    value = clean_text(value)

    if not value and blank_zero:
        return 0.0

    value = value.replace("INR", "").replace("₹", "")
    value = value.replace(",", "").strip()

    if not re.fullmatch(r"\d+(\.\d+)?", value):
        raise ValueError("Invalid money")

    return float(value)


def parse_qty(value):
    value = clean_text(value)

    if not re.fullmatch(r"\d+", value):
        raise ValueError("Invalid quantity")

    qty = int(value)

    if qty < 1:
        raise ValueError("Invalid quantity")

    return qty


def normalize_sku(value):
    sku = clean_text(value).upper()
    match = re.fullmatch(r"S(\d+)", sku)

    if match:
        return "S" + match.group(1).zfill(4)

    return sku


def get_week(filename):
    match = re.search(r"w(\d+)", filename.lower())
    return int(match.group(1)) if match else None


def get_source_from_filename(filename):
    name = filename.lower()

    for source in SOURCE_ORDER:
        if name.startswith(source + "_"):
            return source

    return None


def get_fields(row, source):
    if source == "web":
        return (
            row["order_id"], row["order_date"], row["sku"],
            row["qty"], row["unit_price_inr"],
            row["discount_inr"], row["city"], row["pay_mode"]
        )

    if source == "app":
        return (
            row["OrderID"], row["OrderDate"], row["SKU"],
            row["Qty"], row["UnitPrice"], row["Discount"],
            row["City"], row["PayMode"]
        )

    return (
        row["order_ref"], row["order_dt"], row["sku"],
        row["units"], row["price_inr"], row["disc_inr"],
        row["city"], row["payment"]
    )


def load_city_map():
    mapping = {}
    path = DATA / "city_map.csv"

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)

        for row in reader:
            if len(row) >= 2:
                mapping[clean_text(row[0]).lower()] = clean_text(row[1])

    return mapping


def run_pipeline():
    city_map = load_city_map()

    clean_rows = []
    rejection_counts = Counter()
    rejection_details = Counter()
    reconciliation = []
    seen = set()

    files = [
        path for path in DATA.glob("*.csv")
        if path.name.lower() not in ("city_map.csv", "products.csv")
    ]

    files.sort(
        key=lambda p: (
            get_week(p.name) or 0,
            SOURCE_ORDER.get(get_source_from_filename(p.name), 99)
        )
    )

    for path in files:
        source = get_source_from_filename(path.name)
        week = get_week(path.name)

        if source is None or week is None:
            raise ValueError(f"Unexpected weekly filename: {path.name}")

        with open(path, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []
            rows = list(reader)

        received = len(rows)
        kept = 0
        rejected = 0

        if headers != HEADERS[source]:
            reason = "HEADER_MISMATCH"
            rejection_counts[reason] += received
            rejection_details[(source, week, reason)] += received
            rejected = received

        else:
            for row in rows:
                reason = None

                order_id, order_date, sku, qty, price, discount, city, pay_mode = get_fields(
                    row, source
                )

                order_id = clean_text(order_id).upper()
                sku = normalize_sku(sku)

                if not order_id or not sku:
                    reason = "MISSING_KEY"

                elif "TEST" in order_id:
                    reason = "TEST_ORDER"

                if reason is None:
                    try:
                        order_date = parse_date(order_date, source)
                    except (ValueError, TypeError):
                        reason = "BAD_DATE"

                if reason is None:
                    try:
                        price = parse_money(price)
                        discount = parse_money(discount, blank_zero=True)

                        if price <= 0 or price >= 500000:
                            raise ValueError("Invalid price")

                    except (ValueError, TypeError):
                        reason = "BAD_MONEY"

                if reason is None:
                    try:
                        qty = parse_qty(qty)
                    except (ValueError, TypeError):
                        reason = "BAD_QTY"

                key = (source, order_id, sku)

                if reason is None and key in seen:
                    reason = "DUPLICATE"

                if reason:
                    rejection_counts[reason] += 1
                    rejection_details[(source, week, reason)] += 1
                    rejected += 1
                    continue

                seen.add(key)

                city_key = clean_text(city).lower()
                city_name = city_map.get(city_key, "Unknown") if city_key else "Unknown"

                gross = qty * price
                net = gross - discount

                clean_rows.append({
                    "source": source,
                    "week": week,
                    "order_id": order_id,
                    "order_date": order_date,
                    "sku": sku,
                    "qty": qty,
                    "unit_price_inr": f"{price:.2f}",
                    "discount_inr": f"{discount:.2f}",
                    "city": city_name,
                    "pay_mode": clean_text(pay_mode),
                    "gross_inr": f"{gross:.2f}",
                    "net_inr": f"{net:.2f}"
                })

                kept += 1

        reconciliation.append({
            "source": source,
            "week": week,
            "received": received,
            "kept": kept,
            "rejected": rejected
        })

    clean_columns = [
        "source", "week", "order_id", "order_date", "sku",
        "qty", "unit_price_inr", "discount_inr", "city",
        "pay_mode", "gross_inr", "net_inr"
    ]

    with open(OUT / "clean_sales.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=clean_columns)
        writer.writeheader()
        writer.writerows(clean_rows)

    with open(OUT / "rejection_report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["source", "week", "reason", "rows"]
        )
        writer.writeheader()

        for source, week, reason in sorted(
            rejection_details,
            key=lambda x: (x[1], SOURCE_ORDER[x[0]], REASONS.index(x[2]))
        ):
            writer.writerow({
                "source": source,
                "week": week,
                "reason": reason,
                "rows": rejection_details[(source, week, reason)]
            })

    with open(OUT / "reconciliation.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["source", "week", "received", "kept", "rejected"]
        )
        writer.writeheader()
        writer.writerows(reconciliation)

    for item in reconciliation:
        assert item["received"] == item["kept"] + item["rejected"]

    assert sum(rejection_counts.values()) == sum(
        item["rejected"] for item in reconciliation
    )

    assert sum(rejection_details.values()) == sum(rejection_counts.values())

    print("Pipeline completed!")
    print("Total rows received:", sum(x["received"] for x in reconciliation))
    print("Total rows kept:", len(clean_rows))
    print("Total rows rejected:", sum(rejection_counts.values()))
    print("Output files saved in:", OUT)


if __name__ == "__main__":
    run_pipeline()
