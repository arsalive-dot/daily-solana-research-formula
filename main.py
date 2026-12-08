"""Write the Daily Solana Research Formula entry to /output/entry.txt.

Stdlib only. Writes via a temp file in the same directory, then an
atomic os.replace, then chmod 644, so a partial write never lands.
"""

import os
import tempfile

ENTRY = (
    "06:00 UTC Prefect flow: 1) Pull SOL price+volume (Binance, CoinGecko), "
    "on-chain activity (Helius, Dune), TVL+flows (DefiLlama), funding/OI "
    "(Coinglass), sentiment (Santiment, LunarCrush). 2) Drop feeds stale over "
    "5 min; retry twice, then continue and flag the gap. 3) Alert if 24h move "
    "over 7% with volume over 1.6x 30d median, funding over 0.06%, or a whale "
    "transfer over $2M. 4) Noise rule: single-source moves under 4% logged, "
    "never alerted. 5) Telegram alerts; Notion digest 07:00; dedup (signal, "
    "date) 12h; third repeat pages PagerDuty. Backoff 30s, Helius 50 req/min, "
    "$3/day cap; Sundays same."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY
    if not (1 <= len(text) <= 600):
        raise ValueError("entry must be 1-600 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
