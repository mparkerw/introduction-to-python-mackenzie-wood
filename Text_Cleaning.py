kept = 0
with open("raw.txt",encoding="utf-8") as r:
    with open("clean.txt","a",encoding="utf-8") as c:
        for line in r: 
            line = " ".join(line.lower().split())
            if line == "":
                continue
            else:
                kept += 1
                c.write(str(kept) + ": " + line + "\n")

print("Lines Kept:",kept)