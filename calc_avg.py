import csv
from pathlib import Path

csv_path = Path("result/visa/k_1/csv/Seed_111-results.csv")

values = []
with csv_path.open(newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        value = row.get("i_roc")
        if value:
            values.append(float(value))

if values:
    avg = sum(values) / len(values)
    print(f"平均正确率: {avg:.2f}")
else:
    print("未找到任何有效的 i_roc 数据。")