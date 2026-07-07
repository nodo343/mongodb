import random
from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017/")


db = client["shop"]
products_collection = db["products"]


products_collection.delete_many({})

categories = ["Electronics", "Books", "Clothes"]
products_list = []

for i in range(1, 51):
    name = f"Product {i}"
    category = random.choice(categories)
    price = round(random.uniform(50, 3000), 2)  # ფასი 50-დან 3000-მდე
    quantity = random.randint(0, 100)  # რაოდენობა 0-დან 100-მდე
    available = False if quantity == 0 else True  # False თუ რაოდენობა 0-ია

    product = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "available": available,
    }
    products_list.append(product)

products_collection.insert_many(products_list)
print("--- 50 პროდუქტი წარმატებით აიტვირთა ბაზაში! ---\n")

print("================ ALL PRODUCTS ================")
for prod in products_collection.find():
    print(prod)

print("\n============ AVAILABLE PRODUCTS ============")
for prod in products_collection.find({"available": True}):
    print(
        f"{prod['name']} | რაოდენობა: {prod['quantity']} | ხელმისაწვდომია: {prod['available']}"
    )

print("\n============ PRODUCTS PRICE > 1000 ============")
for prod in products_collection.find({"price": {"$gt": 1000}}):
    print(f"{prod['name']} | ფასი: {prod['price']} ლარი")

print("\n============ COUNT BY CATEGORY ============")
pipeline = [{"$group": {"_id": "$category", "count": {"$sum": 1}}}]
category_counts = products_collection.aggregate(pipeline)
for cat in category_counts:
    print(f"კატეგორია: {cat['_id']} -> {cat['count']} პროდუქტი")

print("\n============ UPDATE PRODUCT ============")
target_product = "Product 10"
new_quantity = 25
new_availability = False if new_quantity == 0 else True

products_collection.update_one(
    {"name": target_product},
    {"$set": {"quantity": new_quantity, "available": new_availability}},
)

updated_prod = products_collection.find_one({"name": target_product})
print(f"განახლდა '{target_product}':")
print(updated_prod)

client.close()