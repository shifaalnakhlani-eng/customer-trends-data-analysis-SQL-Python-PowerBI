import csv
from pathlib import Path
import sys
import pandas as pd

root = Path(__file__).resolve().parent
data = pd.read_csv(root / "customer_shopping_behavior.csv")
data.columns = (data.columns.str.lower().str.replace(" (usd)", "", regex=False)
                .str.replace(" ", "_", regex=False))
data["age_group"] = pd.qcut(data.age, 4, labels=["Young Adult","Adult","Middle-aged","Senior"])
fields = ["customer_id","gender","purchase_amount","discount_applied","item_purchased","review_rating",
          "shipping_type","subscription_status","previous_purchases","category","age_group"]
rows = data[fields]
assert rows.customer_id.is_unique and len(rows) == 3900 and rows.purchase_amount.sum() == 233081
rows.to_csv(sys.stdout, index=False, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
