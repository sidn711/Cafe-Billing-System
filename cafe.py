# define the menu of restaurant 🍽️
import time
menu = {
    'pizza': 120,
    'pasta': 100,
    'coffee': 80,
    'burger': 60,
    'salad': 50
}

# greet 👋
print("☕ Welcome to your Cafe! 🍕")
time.sleep(3)
print("📜 Menu:")
time.sleep(2)
for item, price in menu.items():
    print(f"👉 {item.capitalize()} : ₹{price}")

order_total = 0
orders = {}   # store item & quantity

# ordering loop 🔁
while True:
    item = input("\n🧾 What item do you want? (type 'no' to finish): ").lower()

    if item == "no":
        break

    if item in menu:
        qty = int(input("📦 Enter quantity: "))
        orders[item] = orders.get(item, 0) + qty
        order_total += menu[item] * qty
        print(f"✅ {qty} x {item.capitalize()} added 😋")
    else:
        print(f"❌ Sorry! '{item}' is not available 😔")

# bill 💰
if order_total == 0:
    print("\n😔 No order placed.")
else:
    print("\n🧾 ===== BILL =====")

    for item, qty in orders.items():
        price = menu[item] * qty
        print(f"👉 {item.capitalize()} x {qty} = ₹{price}")

    gst = order_total * 0.05        # 5% GST
    discount = order_total * 0.10 if order_total >= 500 else 0

    print("--------------------------")
    print(f"🧮 Subtotal : ₹{order_total}")
    print(f"🧾 GST (5%) : ₹{gst:.2f}")
    print(f"🎁 Discount : ₹{discount:.2f}")

    final_amount = order_total + gst - discount
    print("==========================")
    print(f"💵 Total Amount: ₹{final_amount:.2f}")
    print("🙏 Thank you for visiting! ☕😊")


