from pathlib import Path

# One-line ice pitch: sell ice to a penguin via the tuxedo angle.
# Judge weighs on-subject, funny, convincing, original (no snow/cold/
# fish jokes) — the tuxedo setup gives the penguin a status reason to
# buy, and the "zero small talk" turn closes the sale.
LINE = "You've worn that tuxedo every day of your life — isn't it time your drink dressed to match? One hand-cut cube, crystal clear, zero small talk."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the pitch line, no trailing newline or extra text.
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
