import json, os, datetime
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DB_FILE = 'ledger.json'

# Inventory in grams (mg conversion happens at sale)
inventory = {"Turmeric": 10000, "Cumin": 10000, "Chili": 10000, "Garlic": 10000}

recipes = [
    {"name": "Gold Mix (500mg)", "ingredients": {"Turmeric": 0.5}, "sale_price": 12.00, "cost": 4.00},
    {"name": "Power Blend (1000mg)", "ingredients": {"Cumin": 0.5, "Chili": 0.5}, "sale_price": 20.00, "cost": 8.00}
]

def load_data():
    if not os.path.exists(DB_FILE):
        return {"sales": [], "total_profit": 0.0}
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    data = load_data()
    return render_template('index.html', recipes=recipes, sales=data['sales'], total_profit=data['total_profit'])

@app.route('/sell', methods=['POST'])
def sell():
    data = load_data()
    idx = int(request.form.get('idx'))
    qty = int(request.form.get('qty'))
    product = recipes[idx]
    
    profit = (product['sale_price'] - product['cost']) * qty
    data['total_profit'] += profit
    data['sales'].append({
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "name": product['name'],
        "qty": qty,
        "profit": profit
    })
    save_data(data)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)