import os


ENTRY = (
    "HOOK 0-1s 06:00 alarm, bal blurred; VO 'AI traded all night"
    "\u2014win?' LOOP last=first, answer 29s. "
    "CAPS 2-word Anton, yellow $/clock. BEATS 1-7s 02:00 +$2, 7-13s "
    "03:30 -$4 RE-HOOK, 13-21s 05:00 +$8, 21-29s +$18 'again?' "
    "65%@15s. TOOLS GPT+EL 1.05x CapCut 9:16. SERIES same alarm."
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
