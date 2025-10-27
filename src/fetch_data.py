import requests, time, os, argparse, logging, sys

GENRES = {
    "mystery": "http://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
    "poetry": "http://books.toscrape.com/catalogue/category/books/poetry_23/index.html",
    "science": "http://books.toscrape.com/catalogue/category/books/science_22/index.html",
    "travel": "http://books.toscrape.com/catalogue/category/books/travel_2/index.html",
}

def main():
    parser = argparse.ArgumentParser(description="Fetch raw HTML pages for book genres.")
    parser.add_argument("--genres", default="all",
                        help="Comma-separated list of genres to fetch (or 'all'). Options: mystery, poetry, science, travel.")
    parser.add_argument("--delay", type=float, default=0.5, help="Seconds to sleep between requests.")
    parser.add_argument("--retries", type=int, default=3, help="Retries per request.")
    parser.add_argument("--timeout", type=int, default=15, help="Request timeout (seconds).")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    os.makedirs("data/raw", exist_ok=True)

    if args.genres.strip().lower() == "all":
        selected = list(GENRES.keys())
    else:
        requested = [g.strip().lower() for g in args.genres.split(",")]
        unknown = [g for g in requested if g not in GENRES]
        if unknown:
            logging.error(f"Unknown genre(s): {', '.join(unknown)}")
            sys.exit(1)
        selected = requested

    for label in selected:
        url = GENRES[label]
        filename = f"data/raw/{label}-{time.strftime('%Y%m%d-%H%M%S')}.html"

        for attempt in range(1, args.retries + 1):
            try:
                resp = requests.get(url, timeout=args.timeout)
                resp.raise_for_status()
                with open(filename, "wb") as f:
                    f.write(resp.content)
                logging.info(f"Saved {label} HTML to {filename}")
                break
            except Exception as e:
                if attempt == args.retries:
                    logging.error(f"FAILED to fetch {label}: {e}")
                else:
                    backoff = args.delay * attempt
                    logging.info(f"Retrying {label} in {backoff:.1f}s (attempt {attempt}/{args.retries})...")
                    time.sleep(backoff)

        time.sleep(args.delay)

if __name__ == "__main__":
    main()
