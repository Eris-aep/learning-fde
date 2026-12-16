import sys

FREE_SHIPPING = 99.0
SHIPPING_FEE = 8.0
DISCOUNT_1 = 100.0
DISCOUNT_1_AMOUNT = 10.0
DISCOUNT_2 = 200.0
DISCOUNT_2_AMOUNT = 30.0


def parse_line(line):
    parts = line.split()
    if len(parts) < 3:
        return None
    try:
        price = float(parts[1])
        qty = int(parts[2])
    except ValueError:
        return None
    if price < 0 or qty <= 0:
        return None
    return {"name": parts[0], "price": price, "qty": qty}


def load_order(path):
    items = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line[0] == "#":
                    continue
                item = parse_line(line)
                if item is None:
                    print("跳过无法解析的行：", line)
                    continue
                items.append(item)
    except FileNotFoundError:
        print("找不到订单文件：", path)
    return items


def add_item(items, name, price, qty=1):
    for item in items:
        if item["name"] == name:
            item["qty"] = item["qty"] + qty
            return
    items.append({"name": name, "price": price, "qty": qty})


def find_item(items, name):
    for item in items:
        if item["name"] == name:
            return item
    return None


def validate_order(items):
    if not items:
        print("订单是空的")
        return False
    for item in items:
        if item["qty"] <= 0:
            return False
        if item["price"] < 0:
            return False
    return True


def subtotal(items):
    total = 0.0
    for item in items:
        total = total + item["price"] * item["qty"]
    return total


def apply_discount(amount):
    if amount >= DISCOUNT_2:
        return amount - DISCOUNT_2_AMOUNT
    if amount >= DISCOUNT_1:
        return amount - DISCOUNT_1_AMOUNT
    return amount


def shipping_fee(amount):
    if amount >= FREE_SHIPPING:
        return 0.0
    return SHIPPING_FEE


def most_expensive(items):
    if not items:
        return None
    best = items[0]
    for item in items:
        if item["price"] > best["price"]:
            best = item
    return best


def checkout(items):
    sub = subtotal(items)
    after = apply_discount(sub)
    ship = shipping_fee(after)
    return {
        "valid": validate_order(items),
        "subtotal": sub,
        "discount": sub - after,
        "shipping": ship,
        "payable": after + ship,
        "count": len(items),
        "top": most_expensive(items),
        "qty": total_qty(items)
    }


def total_qty(items):
    qty = 0
    for item in items:
        qty = qty + int(item["qty"])
    return qty


def print_items(items):
    if not items:
        print("（购物车是空的）")
        return
    for item in items:
        print("  ", item["name"], "x", item["qty"], "  单价", item["price"])


def print_receipt(result):
    print("=== 购物小票 ===")
    print("商品种类：", result["count"])
    print("小计：", result["subtotal"])
    print("满减：", result["discount"])
    print("运费：", result["shipping"])
    print("应付：", result["payable"])
    print("总件数：", result["qty"])
    top = result["top"]
    if top is not None:
        print("最贵商品：", top["name"])


def main():
    if len(sys.argv) < 2:
        print("用法：python day23_fixed.py <订单文件> [list | find 名称]")
        return
    path = sys.argv[1]
    items = load_order(path)

    if len(sys.argv) >= 3 and sys.argv[2] == "list":
        print("购物车内容：")
        return print_items(items)

    if len(sys.argv) >= 4 and sys.argv[2] == "find":
        found = find_item(items, sys.argv[3])
        if found is None:
            print("没找到：", sys.argv[3])
        else:
            print("找到：", found["name"], "单价", found["price"], "数量", found["qty"])
        return

    print_items(items)
    print()
    print_receipt(checkout(items))


if __name__ == "__main__":
    main()
