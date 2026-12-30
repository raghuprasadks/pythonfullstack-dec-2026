from flask import Flask, jsonify, request

app = Flask(__name__)

# Mock database (a list of dictionaries)
items = [
    {"id": 1, "name": "Apple", "category": "Fruit"},
    {"id": 2, "name": "Carrot", "category": "Vegetable"},
]


@app.route("/")
def home():
  return "Flask API is running! Open F12 -> Console to test CRUD."


# 1. READ (GET all items)
@app.route("/api/items", methods=["GET"])
def get_items():
  return jsonify(items)


# 2. CREATE (POST a new item)
@app.route("/api/items", methods=["POST"])
def create_item():
  new_data = request.get_json()
  # Generate a new ID automatically
  new_id = max([item["id"] for item in items], default=0) + 1

  new_item = {
      "id": new_id,
      "name": new_data.get("name"),
      "category": new_data.get("category"),
  }
  items.append(new_item)
  return (
      jsonify(
          {"status": "success", "message": "Item created", "item": new_item}
      ),
      201,
  )


# 3. UPDATE (PUT an existing item by ID)
@app.route("/api/items/<int:item_id>", methods=["PUT"])
def update_item(item_id):
  update_data = request.get_json()
  for item in items:
    if item["id"] == item_id:
      item["name"] = update_data.get("name", item["name"])
      item["category"] = update_data.get("category", item["category"])
      return jsonify(
          {"status": "success", "message": "Item updated", "item": item}
      )
  return jsonify({"error": "Item not found"}), 404


# 4. DELETE (DELETE an item by ID)
@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
  global items
  initial_len = len(items)
  items = [item for item in items if item["id"] != item_id]

  if len(items) < initial_len:
    return jsonify({"status": "success", "message": f"Item {item_id} deleted"})
  return jsonify({"error": "Item not found"}), 404


# 5. READ (GET an item by ID)
@app.route("/api/items/<int:item_id>", methods=["GET"])
def get_itemsbyid(item_id):
  for item in items:
    if item["id"] == item_id:
      return jsonify(item)
  return jsonify({"error": "Item not found"}), 404

if __name__ == "__main__":
  app.run(debug=True)