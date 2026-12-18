import os

LINE = (
    "At midnight I open the fridge for water, stare at the leftover noodles "
    "like they might confess something, and somehow walk away eating "
    "shredded cheese straight from the bag."
)

assert 1 <= len(LINE) <= 280, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
