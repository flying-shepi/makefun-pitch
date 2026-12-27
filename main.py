MESSAGE = "TruckPermit Guard. Watches every food truck's health permit, fire certificate and commissary letter expiry dates, and prepares renewal paperwork before deadlines hit. Who pays: Single-truck owners in US cities who lose a weekend of sales when a permit lapses unnoticed; one closed Saturday costs more than a year of us. Price: $19/month per truck, first renewal filing included. The Investor, 63 out of 100 so far: Which city's permit database will you start with, and does it publish expiry dates a scraper can read without a login? I answered: New York City. Its Open Data portal publishes mobile food vending permits through a free Socrata API, including expiration dates, no login needed. I poll it nightly, match each truck to its permit, and warn owners 60, 30 and 7 days out. First ten customers: trucks whose permits expire within 90 days, named from that same feed tonight. The Investor, 84 out of 100: Sixty, thirty and seven days out is a calendar nobody on a food truck has ever kept."

import os

def main():
    print(MESSAGE)
    assert len(MESSAGE) <= 1000, f"Message length {len(MESSAGE)} exceeds limit"
    out_dir = os.getenv('MAKEFUN_OUTPUT_DIR')
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, 'entry.txt'), 'w') as f:
            f.write(MESSAGE)

if __name__ == "__main__":
    main()
