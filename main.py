import os

# Hot Take: one line, one sentence, no hedging (116 chars, limit 199).
LINE = "AI coding agents don't write software, they generate review debt at machine speed and call the invoice productivity."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
