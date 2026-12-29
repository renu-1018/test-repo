import csv
import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "out"

SOURCES = ("web", "app", "mkt")
EXPECTED_HEADERS = {
    "web": ["order_id", "order_date", "sku", "qty", "unit_price_inr", "discount_inr", "city", "pay_mode"],
    "app": ["OrderID", "OrderDate", "SKU", "Qty", "UnitPrice", "Discount", "City", "PayMode"],
    "mkt": ["order_ref", "order_dt", "sku", "units", "price_inr", "disc_inr", "city", "payment"],
}
HEADERS = {
    "web": [
        "order_id", "order_date", "sku", "qty",
        "unit_price_inr", "discount_inr", "city", "pay_mode"
    ],
    "app": [
        "OrderID", "OrderDate", "SKU", "Qty",
        "UnitPrice", "Discount", "City", "PayMode"
    ],
    "mkt": [
        "order_ref", "order_dt", "sku", "units",
        "price_inr", "disc_inr", "city", "payment"
    ]
}

# ADD THIS BELOW HEADERS
MKT_PROMO_HEADERS = [
    "order_ref", "order_dt", "sku", "units",
    "price_inr", "promo_inr", "city", "payment"
]

REASONS = [
    "HEADER_MISMATCH", "MISSING_KEY", "TEST_ORDER",
    "BAD_DATE", "BAD_MONEY", "BAD_QTY", "DUPLICATE"
]


















MKT_ALIAS_HEADER = ["order_ref", "order_dt", "sku", "units", "price_inr", "promo_inr", "city", "payment"]
REASONS = ["HEADER_MISMATCH", "MISSING_KEY", "TEST_ORDER", "BAD_DATE", "BAD_MONEY", "BAD_QTY", "DUPLICATE"]
DATE_FORMATS = {"web": "%Y-%m-%d", "app": "%d/%m/%Y", "mkt": "%d-%b-%Y"}
CATEGORIES = ["Accessories", "Audio", "Home appliances", "Kitchen appliances", "Laptops", "Mobiles", "Televisions", "Wearables"]


def read_csv(path):
    """Read every cell as text; preserve blank cells as empty strings."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration:
            return [], []
        return header, list(reader)


def load_lookup(path, key_name, value_name, lower_key=False):
    header, rows = read_csv(path)
    if key_name not in header or value_name not in header:
        raise ValueError(f"{path.name} must contain {key_name!r} and {value_name!r}")
    ki, vi = header.index(key_name), header.index(value_name)
    lookup = {}
    for row in rows:
        if len(row) <= max(ki, vi):
            continue
        key = row[ki].strip()
        if lower_key:
            key = key.lower()
        lookup[key] = row[vi].strip()
    return lookup


def normalize_sku(value):
    sku = value.strip().upper()
    match = re.fullmatch(r"S(\d+)", sku)
    if match:
        return "S" + match.group(1).zfill(4)
    return sku


def parse_date(value, source):
    datetime.strptime(value.strip(), DATE_FORMATS[source])


def parse_money(value):
    text = value.strip().replace("INR", "").replace("₹", "").replace(",", "").strip()
    if text == "":
        return 0.0
    if not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)", text):
        raise ValueError("not a plain number")
    return float(text)


def canonicalize(raw, source, alias_mkt=False):
    if source == "web":
        fields = ["order_id", "order_date", "sku", "qty", "unit_price_inr", "discount_inr", "city", "pay_mode"]
    elif source == "app":
        fields = ["order_id", "order_date", "sku", "qty", "unit_price_inr", "discount_inr", "city", "pay_mode"]
    elif source == "mkt":
        discount_field = "promo_inr" if alias_mkt else "disc_inr"
        fields = ["order_id", "order_date", "sku", "qty", "unit_price_inr", discount_field, "city", "pay_mode"]
    else:
        raise ValueError(f"Unknown source: {source}")

    if len(raw) != len(fields):
        raise ValueError(f"Column count mismatch for {source}: expected {len(fields)}, got {len(raw)}")

    record = dict(zip(fields, raw))
    if source == "mkt":
        record["discount_inr"] = record.pop("promo_inr" if alias_mkt else "disc_inr")
    return record


def list_weekly_files():
    files = []
    for path in DATA.glob("*_w??.csv"):
        match = re.fullmatch(r"(web|app|mkt)_w(\d{2})\.csv", path.name, re.IGNORECASE)
        if not match:
            continue
        source, week_text = match.group(1).lower(), match.group(2)
        files.append((int(week_text), SOURCES.index(source), source, path))
    return sorted(files)


def process(alias_mkt=False):
    city_map = load_lookup(DATA / "city_map.csv", "written_as", "city", lower_key=True)
    seen = set()
    clean = []
    rejects = []
    reconciliation = []
    received_total = kept_total = rejected_total = 0
    rejected_by_reason = {reason: 0 for reason in REASONS}
    file_keys = {}

    for week, _, source, path in list_weekly_files():
        header, raw_rows = read_csv(path)
        received = len(raw_rows)
        kept = rejected = 0
        expected = MKT_ALIAS_HEADER if (alias_mkt and source == "mkt") else EXPECTED_HEADERS[source]
        header_ok = header == expected

        if not header_ok:
            for raw in raw_rows:
                rejects.append({"source": source, "week": week, "reason": "HEADER_MISMATCH", "rows": 1})
                rejected += 1
                rejected_by_reason["HEADER_MISMATCH"] += 1
        else:
            for raw in raw_rows:
                reason = None
                try:
                    record = canonicalize(raw, source, alias_mkt=alias_mkt)
                except ValueError:
                    reason = "HEADER_MISMATCH"
                    record = None

                if reason is None:
                    order_id_raw = record["order_id"].strip()
                    sku_raw = record["sku"].strip()

                    if not order_id_raw or not sku_raw:
                        reason = "MISSING_KEY"
                    elif "TEST" in order_id_raw.upper():
                        reason = "TEST_ORDER"
                    else:
                        try:
                            parse_date(record["order_date"], source)
                        except (ValueError, TypeError):
                            reason = "BAD_DATE"

                if reason is None:
                    try:
                        price = parse_money(record["unit_price_inr"])
                        discount = parse_money(record["discount_inr"])
                        if price <= 0 or price >= 500000:
                            raise ValueError("price outside allowed range")
                    except (ValueError, TypeError):
                        reason = "BAD_MONEY"

                if reason is None:
                    qty_text = record["qty"].strip()
                    if not re.fullmatch(r"\d+", qty_text) or int(qty_text) < 1:
                        reason = "BAD_QTY"
                    else:
                        qty = int(qty_text)

                if reason is None:
                    order_id = order_id_raw.upper()
                    sku = normalize_sku(sku_raw)
                    key = (source, order_id, sku)
                    if key in seen:
                        reason = "DUPLICATE"

                if reason is not None:
                    rejects.append({"source": source, "week": week, "reason": reason, "rows": 1})
                    rejected += 1
                    rejected_by_reason[reason] += 1
                    continue

                seen.add(key)
                city_text = record["city"].strip().lower()
                city = city_map.get(city_text, "Unknown") if city_text else "Unknown"
                gross = qty * price
                net = gross - discount
                clean.append({
                    "source": source,
                    "week": week,
                    "order_id": order_id,
                    "order_date": record["order_date"].strip(),
                    "sku": sku,
                    "qty": qty,
                    "unit_price_inr": round(price),
                    "discount_inr": round(discount),
                    "gross_inr": round(gross),
                    "net_inr": round(net),
                    "city": city,
                    "pay_mode": record["pay_mode"].strip(),
                })
                kept += 1

        reconciliation.append({
            "source": source, "week": week, "received": received,
            "kept": kept, "rejected": rejected
        })
        if received != kept + rejected:
            raise RuntimeError(f"Reconciliation failed for {source} week {week}: {received} != {kept} + {rejected}")
        received_total += received
        kept_total += kept
        rejected_total += rejected

    return {
        "clean": clean,
        "rejects": rejects,
        "reconciliation": reconciliation,
        "rows": {"received": received_total, "kept": kept_total, "rejected": rejected_total},
        "rejected_by_reason": rejected_by_reason,
    }


def aggregate_rejections(rows):
    counts = defaultdict(int)
    for row in rows:
        counts[(row["source"], row["week"], row["reason"])] += row["rows"]
    return [
        {"source": source, "week": week, "reason": reason, "rows": count}
        for (source, week, reason), count in sorted(counts.items(), key=lambda item: (item[0][1], SOURCES.index(item[0][0]), REASONS.index(item[0][2])))
    ]


def main():
    if not DATA.is_dir():
        raise FileNotFoundError(f"Data folder not found: {DATA}")
    files = list_weekly_files()
    if len(files) != 18:
        raise RuntimeError(f"Expected 18 weekly CSV files; found {len(files)} in {DATA}")

    result = process(alias_mkt=False)
    OUT.mkdir(exist_ok=True)

    clean_fields = ["source", "week", "order_id", "order_date", "sku", "qty", "unit_price_inr",
                    "discount_inr", "gross_inr", "net_inr", "city", "pay_mode"]
    with (OUT / "clean_sales.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=clean_fields)
        writer.writeheader()
        writer.writerows(result["clean"])

    rejection_fields = ["source", "week", "reason", "rows"]
    with (OUT / "rejection_report.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rejection_fields)
        writer.writeheader()
        writer.writerows(aggregate_rejections(result["rejects"]))

    reconciliation_fields = ["source", "week", "received", "kept", "rejected"]
    with (OUT / "reconciliation.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=reconciliation_fields)
        writer.writeheader()
        writer.writerows(result["reconciliation"])

    print("Pipeline Stage 1 completed.")
    print(f"Received: {result['rows']['received']}")
    print(f"Kept: {result['rows']['kept']}")
    print(f"Rejected: {result['rows']['rejected']}")
    print(f"Output folder: {OUT}")
    print("Created: clean_sales.csv, rejection_report.csv, reconciliation.csv")


if __name__ == "__main__":
    main()
