from collections import Counter
import csv
from decimal import Decimal
import json
from pathlib import Path

root = Path(__file__).resolve().parent
with (root/"customer_shopping_behavior.csv").open(newline="",encoding="utf-8-sig") as source:
    rows=list(csv.DictReader(source))
assert len(rows)==len({r["Customer ID"] for r in rows})
revenue=Counter()
subscriptions=Counter()
for r in rows:
    revenue[r["Category"]]+=Decimal(r["Purchase Amount (USD)"])
    subscriptions[r["Subscription Status"]]+=1
total=sum(revenue.values())
report={
 "title":"Customer shopping behavior",
 "subtitle":"Portfolio data preview · customer shopping dataset",
 "cards":[["Customers",f"{len(rows):,}"],["Purchase amount",f"USD {total:,.0f}"],
          ["Subscribed",f"{subscriptions['Yes']/len(rows):.1%}"]],
 "panels":[{"title":"Purchase amount by category","suffix":" USD","rows":[[k,float(v)] for k,v in revenue.most_common()]},
           {"title":"Customers by subscription status","suffix":"","rows":[[k,v] for k,v in subscriptions.most_common()]}],
 "note":"Values are calculated from the repository CSV. Power BI workbook available separately."
}
(root/"previews/dashboard-data.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report["cards"]))
