from fastapi import FastAPI


app = FastAPI()

@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello, {name}!"}

@app.get("/get_items/{cuisine}")
def get_items(cuisine: str):
    items = {
        "pakistani": ["Aalu Paratha", "Sag", "Chicken Karahi"],
        "italian": ["pizza", "pasta", "lasagna"],
        "mexican": ["tacos", "burritos", "quesadillas"],
        "japanese": ["sushi", "ramen", "tempura"]
    }
    valid_cuisines = items.keys()
    if cuisine.lower() not in valid_cuisines:
        return {"error": f"Invalid cuisine. Valid options are: {', '.join(valid_cuisines)}"}   
    else:   
        return {"items": items.get(cuisine.lower(), [])}


@app.get("/get_coupons/{code}")
def get_coupons(code: str):
    coupons = {
        "SAVE10": "10% off",
        "SAVE20": "20% off",
        "SAVE30": "30% off"
    }
    if code.upper() in coupons:
        return {"discount": coupons[code.upper()]}
    else:
        return {"error": "Invalid coupon code."}
         
        