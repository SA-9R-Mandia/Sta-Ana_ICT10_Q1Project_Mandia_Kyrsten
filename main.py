from pyscript import display

restaurant_name = "Slice of Life Pizza"
owner_name = "Unknown"

year_since = 2100

tax_rate = 0.08  # 8% tax

has_delivery = True
is_dine_in = True
is_takeaway = False

product_names = ["Pepperoni Pizza", "Cheese Pizza", "Spinach Pizza", "Cheesy Fries"]
beverages = ["Lemonade", "Elixir of Life"]

business_hours = ("9:00 AM", "9:00 PM")

menu = {
    "Pepperoni Pizza": 300.00,
    "Cheese Pizza": 300.00,
    "Spinach Pizza": 300.00,
    "Cheesy Fries": 50.00,
    "Lemonade": 25.00,
    "Elixir of Life": 20.00
}

common_allergens = {"gluten", "dairy", "egg", "soy", "tomato"}

display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

display(product_names[0], target="prod1")
display(f"₱{menu['Pepperoni Pizza']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu['Cheese Pizza']:.2f}", target="price2")
display(product_names[2], target="prod3")
display(f"₱{menu['Spinach Pizza']:.2f}", target="price3")
display(product_names[3], target="prod4")
display(f"₱{menu['Cheesy Fries']:.2f}", target="price4")

display(beverages[0], target="prod5")
display(f"₱{menu['Lemonade']:.2f}", target="price5")
display(beverages[1], target="prod6")
display(f"₱{menu['Elixir of Life']:.2f}", target="price6")



display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")



display(f"Dine-in Available", target="orderType")
