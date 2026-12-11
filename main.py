import os

ENTRY = "Error 404: Adult not found — the laundry chair is now wearing your clothes."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
