import os

# 1. Define the folder structure
base_dir = "spice"
folders = ["static", "templates"]

# 2. Create the directories
for folder in folders:
    os.makedirs(os.path.join(base_dir, folder), exist_ok=True)
    print(f"Created folder: {base_dir}/{folder}")

# 3. Define the HTML content (index.html)
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8"><title>Spice Co. | Powered Powder</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #1a1a1a; color: #eee; font-family: sans-serif; }
        .sidebar { background: #000; height: 100vh; position: fixed; width: 260px; border-right: 1px solid #dab040; padding: 20px; }
        .main { margin-left: 280px; padding: 40px; }
        .gold-text { color: #dab040; }
        .card { background: #252525; border: 1px solid #444; color: white; margin-bottom: 20px; }
        .btn-gold { background: #dab040; color: black; font-weight: bold; }
        .btn-gold:hover { background: #b89230; }
        input, select { background: #333 !important; color: white !important; border: 1px solid #555 !important; }
        .logo-placeholder { border: 2px solid #dab040; height: 150px; display: flex; align-items: center; justify-content: center; margin-bottom: 20px; border-radius: 10px; }
    </style>
</head>
<body>
    <div class="sidebar">
        <div class="logo-placeholder">
            <img src="{{ url_for('static', filename='logo.png') }}" alt="LOGO" style="max-height: 130px;">
        </div>
        <h3 class="gold-text text-center">SPICE CO.</h3>
        <hr style="border-color: #dab040;">
        <nav class="nav flex-column">
            <a class="nav-link gold-text" href="#dashboard">Dashboard</a>
            <a class="nav-link gold-text" href="#inventory">Inventory</a>
            <a class="nav-link gold-text" href="#ledger">Ledger (JSON)</a>
        </nav>
    </div>

    <div class="main">
        <h2>Business Overview</h2>
        <div class="row">
            <div class="col-md-4">
                <div class="card p-3">
                    <h6>Total Profit</h6>
                    <h2 class="gold-text">${{ total_profit }}</h2>
                </div>
            </div>
        </div>

        <h4 class="mt-4">Sell Spice Packets</h4>
        <div class="row">
            {% for recipe in recipes %}
            <div class="col-md-6">
                <div class="card p-3">
                    <h5>{{ recipe.name }}</h5>
                    <p class="small text-secondary">Price: ${{ recipe.sale_price }}</p>
                    <form action="/sell" method="POST" class="d-flex gap-2">
                        <input type="hidden" name="idx" value="{{ loop.index0 }}">
                        <input type="number" name="qty" class="form-control w-25" value="1" min="1">
                        <button class="btn btn-gold w-75">Confirm Sale</button>
                    </form>
                </div>
            </div>
            {% endfor %}
        </div>

        <h4 class="mt-5" id="ledger">Transaction Ledger</h4>
        <div class="card">
            <table class="table table-dark table-hover mb-0">
                <thead><tr><th>Time</th><th>Item</th><th>Qty</th><th>Profit</th></tr></thead>
                <tbody>
                    {% for sale in sales|reverse %}
                    <tr>
                        <td>{{ sale.time }}</td>
                        <td>{{ sale.name }}</td>
                        <td>{{ sale.qty }}</td>
                        <td class="gold-text">${{ sale.profit }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</body>
</html>
"""

# 4. Define the Python logic (app.py)
python_content = """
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
"""

# 5. Write the files
with open(os.path.join(base_dir, "app.py"), "w") as f:
    f.write(python_content.strip())

with open(os.path.join(base_dir, "templates", "index.html"), "w") as f:
    f.write(html_content.strip())

print("\\n--- SUCCESS ---")
print("1. Your 'spice' folder is ready.")
print("2. Move your 'logo.png' into spice/static/")
print("3. Run 'python spice/app.py' to start your business app!")