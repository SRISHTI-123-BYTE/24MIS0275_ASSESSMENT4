def process_order(products, coupon=""):
    subtotal = 0

    for p in products:
        if not p["id"]:
            raise ValueError("Invalid product")

        if p["quantity"] <= 0:
            raise ValueError("Invalid quantity")

        if p["stock"] < p["quantity"]:
            raise ValueError("Out of stock")

        if p["price"] <= 0:
            raise ValueError("Invalid price")

        subtotal += p["quantity"] * p["price"]

    item_discount = sum(
        p["quantity"] * p["price"] * p["discount"] / 100
        for p in products
    )

    category_discount = 0

    for p in products:
        amount = p["quantity"] * p["price"]

        if p["category"].lower() == "electronics":
            category_discount += amount * 0.10
        elif p["category"].lower() == "clothing":
            category_discount += amount * 0.15
        elif p["category"].lower() == "groceries":
            category_discount += amount * 0.05

    if coupon == "SAVE10":
        coupon_discount = subtotal * 0.10
    elif coupon == "SAVE20" and subtotal >= 5000:
        coupon_discount = subtotal * 0.20
    elif coupon == "":
        coupon_discount = 0
    else:
        raise ValueError("Invalid coupon")

    total_discount = item_discount + category_discount + coupon_discount

    if total_discount > subtotal * 0.50:
        total_discount = subtotal * 0.50

    taxable_amount = subtotal - total_discount

    bulk_discount = 0

    total_quantity = sum(p["quantity"] for p in products)

    if total_quantity >= 10:
        bulk_discount = taxable_amount * 0.05
        taxable_amount -= bulk_discount

    gst = taxable_amount * 0.18

    if taxable_amount >= 2000:
        shipping = 0
    else:
        shipping = 100

    final_amount = taxable_amount + gst + shipping

    return {
        "subtotal": subtotal,
        "item_discount": item_discount,
        "category_discount": category_discount,
        "coupon_discount": coupon_discount,
        "bulk_discount": bulk_discount,
        "gst": gst,
        "shipping": shipping,
        "final_amount": final_amount
    }


if __name__ == "__main__":

    products = [
        {
            "id": "P101",
            "category": "Electronics",
            "quantity": 2,
            "price": 1500,
            "discount": 5,
            "stock": 10
        },
        {
            "id": "P102",
            "category": "Clothing",
            "quantity": 1,
            "price": 1000,
            "discount": 10,
            "stock": 5
        }
    ]

    coupon = "SAVE10"

    result = process_order(products, coupon)

    print("\n" + "=" * 60)
    print("          E-COMMERCE ORDER PROCESSING SYSTEM")
    print("=" * 60)

    print("\nPRODUCT DETAILS")
    print("-" * 60)

    for p in products:
        print("Product ID      :", p["id"])
        print("Category        :", p["category"])
        print("Quantity        :", p["quantity"])
        print("Unit Price      :", p["price"])
        print("Discount        :", str(p["discount"]) + "%")
        print("Stock           :", p["stock"])
        print()

    print("-" * 60)
    print("CALCULATION DETAILS")
    print("-" * 60)

    print("Subtotal        :", round(result["subtotal"], 2))
    print("Product Discount:", round(result["item_discount"], 2))
    print("Category Discount:", round(result["category_discount"], 2))
    print("Coupon           :", coupon)
    print("Coupon Discount :", round(result["coupon_discount"], 2))
    print("Bulk Discount   :", round(result["bulk_discount"], 2))
    print("GST (18%)       :", round(result["gst"], 2))
    print("Shipping Charge :", round(result["shipping"], 2))

    print("-" * 60)
    print("FINAL AMOUNT    :", round(result["final_amount"], 2))
    print("-" * 60)

    print("\nORDER STATUS    : PROCESSED SUCCESSFULLY")

    print("=" * 60)