
def get_canonical_row(raw, source, alias_mkt=False):

    if source == "web":
        fields = [
            "order_id", "order_date", "sku", "qty",
            "unit_price_inr", "discount_inr", "city", "pay_mode"
        ]

    elif source == "app":
        fields = [
            "order_id", "order_date", "sku", "qty",
            "unit_price_inr", "discount_inr", "city", "pay_mode"
        ]

    elif source == "mkt":
        discount_field = "promo_inr" if alias_mkt else "disc_inr"

        fields = [
            "order_id", "order_date", "sku", "qty",
            "unit_price_inr", discount_field, "city", "pay_mode"
        ]

    else:
        raise ValueError(f"Unknown source: {source}")

    if len(raw) != len(fields):
        raise ValueError(
            f"Column count mismatch for {source}: "
            f"expected {len(fields)}, got {len(raw)}"
        )

    record = dict(zip(fields, raw))

    if source == "mkt":
        record["discount_inr"] = record.pop(
            "promo_inr" if alias_mkt else "disc_inr"
        )

    return record
