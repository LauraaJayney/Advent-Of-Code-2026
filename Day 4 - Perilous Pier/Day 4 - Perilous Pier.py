import pandas as pd

def check_pattern(code, p):
    for p in range(1, len(code) + 1): #in the entire string, check if the characters at positions i % p are consistent
                slots = ["?"] * p #slots to hold the characters at each position modulo p
                for i, ch in enumerate(code): #for each character in the code, check if it can fit into the slots
                    if ch != "?": #when the character is not a wildcard, check if it can fit into the slot
                        if slots[i % p] not in ("?", ch): #if the slot is not empty and does not match the character, break
                            break
                        slots[i % p] = ch # if the slot is empty or matches the character, fill the slot with the character
                else:
                    return "".join(slots)

df = pd.read_csv("Day 4 - Perilous Pier/input.csv", header=None, names=["barcodes"])

total_transactions = 0

for code in df.barcodes:
        checked = check_pattern(code, len(code))
        total_transactions += len(checked)

print(f"Total transactions: {total_transactions}")

#Part 2 - Actually... it's one large barcode
long_barcode = "".join(df["barcodes"].dropna().astype(str))
pattern = check_pattern(long_barcode, len(long_barcode))
print(f"Long barcode: {long_barcode}")
print(f"Pattern: {pattern}")
print(f"Pattern length: {len(pattern)}")