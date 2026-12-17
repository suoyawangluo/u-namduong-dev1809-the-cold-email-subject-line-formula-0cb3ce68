import os

ENTRY = """Formula: [Name] — [peer company] cut [pain metric] [X%] in [days]. Want the playbook?
Example: Maya — Bright Dental cut no-shows 31% in 30 days. Want the playbook?
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
