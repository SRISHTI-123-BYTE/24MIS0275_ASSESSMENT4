from OrderManagement import process_order

passed = 0
failed = 0

def show_test(no, name, inputs, expected, actual):
    global passed, failed

    if expected == "Error":
        result = "PASS" if str(actual).startswith("Error") else "FAIL"
    else:
        result = "PASS" if expected == actual else "FAIL"

    print("\n" + "=" * 80)
    print(f"TEST CASE {no}")
    print("=" * 80)
    print("Test Name       :", name)
    print("Input           :", inputs)
    print("Expected Result :", expected)
    print("Actual Result   :", actual)
    print("Test Result     :", result)

    if result == "PASS":
        passed += 1
    else:
        failed += 1


def p(pid="P1", category="General", quantity=1, price=1000, discount=0, stock=20):
    return {
        "id": pid,
        "category": category,
        "quantity": quantity,
        "price": price,
        "discount": discount,
        "stock": stock
    }


print("\n" + "=" * 80)
print("          E-COMMERCE ORDER PROCESSING SYSTEM")
print("                       QA TESTING")
print("=" * 80)


try:
    r = process_order([p()])
    show_test(1, "Single Product",
              "Product=P1, Quantity=1, Price=1000",
              1000, r["subtotal"])
except Exception as e:
    show_test(1, "Single Product", "Product=P1", 1000, "Error: " + str(e))


try:
    r = process_order([
        p("P1", "General", 2, 1000),
        p("P2", "General", 1, 500)
    ])
    show_test(2, "Multiple Products",
              "P1 Qty=2 Price=1000, P2 Qty=1 Price=500",
              2500, r["subtotal"])
except Exception as e:
    show_test(2, "Multiple Products", "2 products", 2500, "Error: " + str(e))


try:
    process_order([p(quantity=0)])
    show_test(3, "Zero Quantity",
              "Quantity=0", "Error", "Order Accepted")
except ValueError as e:
    show_test(3, "Zero Quantity",
              "Quantity=0", "Error", "Error: " + str(e))


try:
    process_order([p(quantity=-1)])
    show_test(4, "Negative Quantity",
              "Quantity=-1", "Error", "Order Accepted")
except ValueError as e:
    show_test(4, "Negative Quantity",
              "Quantity=-1", "Error", "Error: " + str(e))


try:
    process_order([p("", "General", 1, 1000)])
    show_test(5, "Invalid Product",
              "Product ID is empty", "Error", "Order Accepted")
except ValueError as e:
    show_test(5, "Invalid Product",
              "Product ID is empty", "Error", "Error: " + str(e))


try:
    process_order([p(stock=2, quantity=5)])
    show_test(6, "Out of Stock",
              "Quantity=5, Stock=2", "Error", "Order Accepted")
except ValueError as e:
    show_test(6, "Out of Stock",
              "Quantity=5, Stock=2", "Error", "Error: " + str(e))


try:
    r = process_order([p("P1", "General", 2, 1000, 10)])
    show_test(7, "Product Discount",
              "Quantity=2, Price=1000, Discount=10%",
              200, r["item_discount"])
except Exception as e:
    show_test(7, "Product Discount",
              "Discount=10%", 200, "Error: " + str(e))


try:
    r = process_order([p("P1", "Electronics", 1, 1000)])
    show_test(8, "Electronics Category Discount",
              "Category=Electronics, Price=1000",
              100, r["category_discount"])
except Exception as e:
    show_test(8, "Electronics Category Discount",
              "Electronics", 100, "Error: " + str(e))


try:
    r = process_order([p(price=1000)], "SAVE10")
    show_test(9, "Valid Coupon",
              "Subtotal=1000, Coupon=SAVE10",
              100, r["coupon_discount"])
except Exception as e:
    show_test(9, "Valid Coupon",
              "Coupon=SAVE10", 100, "Error: " + str(e))


try:
    process_order([p(price=1000)], "INVALID")
    show_test(10, "Invalid Coupon",
              "Coupon=INVALID", "Error", "Coupon Accepted")
except ValueError as e:
    show_test(10, "Invalid Coupon",
              "Coupon=INVALID", "Error", "Error: " + str(e))


try:
    r = process_order([p(price=6000)], "SAVE20")
    show_test(11, "Coupon Above Minimum Amount",
              "Subtotal=6000, Coupon=SAVE20",
              1200, r["coupon_discount"])
except Exception as e:
    show_test(11, "Coupon Above Minimum Amount",
              "SAVE20", 1200, "Error: " + str(e))


try:
    process_order([p(price=4000)], "SAVE20")
    show_test(12, "Coupon Below Minimum Amount",
              "Subtotal=4000, Coupon=SAVE20",
              "Error", "Coupon Accepted")
except ValueError as e:
    show_test(12, "Coupon Below Minimum Amount",
              "Subtotal=4000, Coupon=SAVE20",
              "Error", "Error: " + str(e))


try:
    r = process_order([p(price=1000)])
    show_test(13, "GST Calculation",
              "Subtotal=1000, GST=18%",
              180, r["gst"])
except Exception as e:
    show_test(13, "GST Calculation",
              "Subtotal=1000", 180, "Error: " + str(e))


try:
    r = process_order([p(price=1000)])
    show_test(14, "Shipping Charge",
              "Order Amount=1000",
              100, r["shipping"])
except Exception as e:
    show_test(14, "Shipping Charge",
              "Order=1000", 100, "Error: " + str(e))


try:
    r = process_order([p(price=2500)])
    show_test(15, "Free Shipping Threshold",
              "Order Amount=2500",
              0, r["shipping"])
except Exception as e:
    show_test(15, "Free Shipping Threshold",
              "Order=2500", 0, "Error: " + str(e))


try:
    r = process_order([p(quantity=10, price=500)])
    show_test(16, "Bulk Order Discount",
              "Quantity=10, Price=500",
              True, r["bulk_discount"] > 0)
except Exception as e:
    show_test(16, "Bulk Order Discount",
              "Quantity=10", True, "Error: " + str(e))


try:
    r = process_order([p("P1", "Clothing", 1, 1000)])
    show_test(17, "Clothing Category Discount",
              "Category=Clothing, Price=1000",
              150, r["category_discount"])
except Exception as e:
    show_test(17, "Clothing Category Discount",
              "Clothing", 150, "Error: " + str(e))


try:
    r = process_order([p("P1", "Groceries", 1, 1000)])
    show_test(18, "Grocery Category Discount",
              "Category=Groceries, Price=1000",
              50, r["category_discount"])
except Exception as e:
    show_test(18, "Grocery Category Discount",
              "Groceries", 50, "Error: " + str(e))


try:
    r = process_order([p(price=1000, discount=60)])
    show_test(19, "Maximum Discount Limit",
              "Price=1000, Discount=60%",
              True, r["item_discount"] > 0 and r["item_discount"] <= 600)
except Exception as e:
    show_test(19, "Maximum Discount Limit",
              "Discount=60%", True, "Error: " + str(e))


try:
    r = process_order([
        p("P1", "Electronics", 2, 1000, 5)
    ], "SAVE10")

    calculated = (
        r["subtotal"]
        - r["item_discount"]
        - r["category_discount"]
        - r["coupon_discount"]
        - r["bulk_discount"]
        + r["gst"]
        + r["shipping"]
    )

    show_test(20, "Final Amount Calculation",
              "Electronics, Qty=2, Price=1000, Discount=5%, Coupon=SAVE10",
              round(calculated, 2),
              round(r["final_amount"], 2))

except Exception as e:
    show_test(20, "Final Amount Calculation",
              "Electronics, Qty=2, Price=1000",
              "Correct Final Amount",
              "Error: " + str(e))


print("\n" + "=" * 80)
print("                         FINAL QA RESULT")
print("=" * 80)
print("Total Test Cases :", passed + failed)
print("Passed           :", passed)
print("Failed           :", failed)

if failed == 0:
    print("Overall Result   : ALL TEST CASES PASSED")
else:
    print("Overall Result   : SOME TEST CASES FAILED")

print("=" * 80)

if failed > 0:
    raise SystemExit(1)
else:
    raise SystemExit(0)