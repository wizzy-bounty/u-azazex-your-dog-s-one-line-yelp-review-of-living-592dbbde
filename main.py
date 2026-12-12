import os

LINE = (
    "★★★★☆ He renamed my sunny spot 'the guest chair,' so I filed a "
    "formal complaint on his pillow; settled out of court for cheese. "
    "Would litigate again."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
