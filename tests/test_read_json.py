import json
from collections import defaultdict

# Load FAQ data
with open("faq_data.json", "r", encoding="utf-8") as f:
    faq_data = json.load(f)

print("✅ DATA VALIDATION REPORT")
print("-" * 40)

# 1️⃣ Total FAQs
print(f"Total number of FAQs: {len(faq_data)}")

# 2️⃣ Category count
category_count = defaultdict(int)
subcategory_count = defaultdict(lambda: defaultdict(int))

for item in faq_data:
    category = item.get("category", "Unknown")
    category_count[category] += 1

    # Handle optional sub_category
    sub_category = item.get("sub_category")
    if sub_category:
        subcategory_count[category][sub_category] += 1

print("\n📂 Categories Found:")
for cat, count in category_count.items():
    print(f"  - {cat}: {count} questions")

# 3️⃣ Sub-category details (if present)
if subcategory_count:
    print("\n📁 Sub-categories Found:")
    for cat, subs in subcategory_count.items():
        for sub, count in subs.items():
            print(f"  - {cat} → {sub}: {count} questions")
else:
    print("\nℹ No sub-categories found.")

print("\n✅ Data structure check completed successfully.")
