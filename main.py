import os

NOTE = "Two drops remain, so I've willed them to whoever finds an eyedropper. Consider it an inheritance. - Executor of the Coffee Estate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(NOTE)

if __name__ == "__main__":
    main()
