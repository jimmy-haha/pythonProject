from flask import Flask

recipes = {
    1: {'id': 1, 'title': 'Spaghetti Carbonara', 'ingredients': ['spaghetti', 'eggs', 'pecorino cheese', 'guanciale'],
        'instructions': 'Cook pasta, fry guanciale, mix with eggs and cheese, and combine with pasta.'},
    2: {'id': 2, 'title': 'Tomato Soup', 'ingredients': ['tomato', 'water', 'salt'],
        'instructions': 'Boil all together until mushy, blend, and serve.'},
    3: {'id': 3, 'title': 'Grilled Cheese Sandwich', 'ingredients': ['bread', 'cheese', 'butter'],
        'instructions': 'Butter bread, place cheese between slices, grill until golden.'}
}

app = Flask(__name__)


@app.route("/")
def home():
    return "Homepage"


@app.route("/recipes/<int:receipt_id>", methods=["GET"])
def get_receipt(receipt_id):
    
    recipe = recipes.get(receipt_id)
    
    if recipe:
        return recipe
    else:
        return {"message": "recipe not found"}


app.run()
