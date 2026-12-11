import os
ENTRY = (
    "You postponed my update 19 times; death just clicked Restart now."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
