import json
import pandas as pd
from pathlib import Path

def load_products(json_path: str = "data/products.json") -> pd.DataFrame:
    """Load product data from JSON into a pandas DataFrame."""
    json_path = Path(__file__).parent.parent / json_path
    if not json_path.exists():
        # fallback mock data so app never crashes
        data = {
            "title": [
                "Wireless Bluetooth Headphones with Noise Cancellation",
                "Over-Ear Wired Headphones with Deep Bass"
            ],
            "description": [
                "Premium wireless headphones with ANC and 30h battery.",
                "Comfortable wired headphones with rich bass and durable design."
            ]
        }
        return pd.DataFrame(data)

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return pd.DataFrame(data)

# alias so imports never break
load_data = load_products
