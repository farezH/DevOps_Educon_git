from fastapi import FastAPI

app = FastAPI(
    title="Práctica GitHub Actions",
    description="Proyecto de ejemplo para práctica con Git Flow y GitHub Actions",
    version="1.0.0"
)

items = []

@app.get("/")
def home():
    return {"message": "Proyecto funcionando correctamente"}

@app.get("/items")
def get_items():
    return {"items": items}

@app.post("/items")
def create_item(item: dict):
    items.append(item)
    return {"message": "Item creado", "item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict):
    if item_id < len(items):
        items[item_id] = item
        return {"message": "Item actualizado", "item": item}
    return {"error": "Item no encontrado"}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id < len(items):
        deleted = items.pop(item_id)
        return {"message": "Item eliminado", "item": deleted}
        return {"error": "Item no encontrado"}
