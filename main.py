import os
# One forecast line, written to /output/entry.txt.

os.makedirs("/output", exist_ok=True)
line = "2027: rent due in dollars, salary paid in pesos, groceries priced by the minute — my landlord texts, 'Pay before lunch; lunch costs more.'"
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
