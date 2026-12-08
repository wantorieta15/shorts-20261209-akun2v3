import os


ENTRY = (
    "HOOK 0-2s: alarm 06:00, blur $; VO 'AI farmed all night \u2014 win?' "
    "LOOP '03:30 broke it.' CAPS 1-word Anton, yellow $/time, lower-3rd. "
    "BEATS 2-8s 02:00 +$2, 8-14s 03:30 -$4 RE-HOOK, 14-22s 05:00 +$8, "
    "22-30s $18+'again?' 60%@15s. TOOLS GPT+EL 1.05x+CapCut 9:16. "
    "SERIES same alarm."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
