# recover.py — Raw SQLite free-space string extractor

def extract_strings(data, min_length=4):
    """Pull readable ASCII strings out of raw bytes."""
    strings = []
    current = []

    for byte in data:
        if 32 <= byte <= 126:  # printable ASCII range
            current.append(chr(byte))
        else:
            if len(current) >= min_length:
                strings.append("".join(current))
            current = []

    if len(current) >= min_length:
        strings.append("".join(current))

    return strings


PAGE_SIZE = 4096

with open("lab.db", "rb") as f:
    raw = f.read()

total_pages = len(raw) // PAGE_SIZE
print(f"Database size: {len(raw)} bytes | Pages: {total_pages}\n")

for page_num in range(total_pages):
    start = page_num * PAGE_SIZE
    end = start + PAGE_SIZE
    page_data = raw[start:end]

    strings = extract_strings(page_data)

    if strings:
        print(f"--- Page {page_num + 1} (offset {hex(start)}) ---")
        for s in strings:
            print(f"  {s}")
        print()