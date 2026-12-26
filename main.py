import os
os.makedirs("/output", exist_ok=True)
msg = "it's me, your mug. empty since noon, watching you yawn at a spreadsheet. refill me by 3:05 or I start telling people you talk to your plants"
assert 1 <= len(msg) <= 160
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(msg)
