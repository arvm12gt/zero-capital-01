import os

LINE = (
    "Sell one thing: 24-hour WordPress speed rescue, white-label, to web agencies drowning in client tickets. "
    "H0-2 (AI assistant): build a 1-page offer + sample before/after report (GTmetrix grade, LCP, fixes). "
    "H2-8: list 40 buyers on Clutch.co + Google Maps 'web design agency' in 3 cities; owner emails from their sites. "
    "Send each: 'Hi [Name] — I fix slow client WordPress sites white-label in 24h: cache, images, plugin bloat, "
    "before/after GTmetrix proof. Flat $250 by Stripe link only when LCP is under 2.5s, $0 if I miss. "
    "Send your slowest client URL, I'll audit it free today.' "
    "H8-30: deliver job 1, AI pair-debugging (backup first; LiteSpeed Cache, ShortPixel free, Query Monitor); send proof + Stripe link, collect $250. "
    "H30-54: same script to 40 more agencies on LinkedIn; deliver job 2, collect $250. "
    "H54-72: revision buffer; if only one sold, offer that agency a second site at $250, same terms. "
    "Total: 2 x $250 = $500, $0 upfront, paid on completion."
)


def validated(text):
    cleaned = " ".join(text.split())
    if not cleaned or len(cleaned) > 1000:
        raise ValueError("entry must be 1-1000 characters")
    if "$500" not in cleaned or "$250" not in cleaned:
        raise ValueError("price math missing")
    return cleaned


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validated(LINE) + "\n")


if __name__ == "__main__":
    main()
