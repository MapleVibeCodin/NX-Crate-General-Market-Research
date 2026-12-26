"""Run on the approved application server with Python 3.10+.
python3 -I check_henefm.py [--item 1082000]
Uses the documentation example ID by default. No database or file writes.
"""
import argparse
import getpass
import json
import sys
import warnings
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def check(fetch, item):
    info = fetch("me")
    expected = {"prices", "history", "listings"}
    if info["kind"] != "app" or not expected.issubset(info["app"]["scopes"]):
        raise ValueError("app scopes")
    limits = info["limits"]
    if limits["daily"] - info["today"]["requests"] < 3 or limits["perMinute"] < 4:
        raise ValueError("quota too small for quick check")

    def endpoint(route):
        result = fetch(f"items/{item}/{route}")
        if str(result["itemId"]) != str(item):
            raise ValueError("item mismatch")
        return result

    def rows(data, name, keys):
        entries = data[name]
        if not isinstance(entries, list) or any(
            not isinstance(row, dict) or not keys.issubset(row) for row in entries
        ):
            raise ValueError("invalid rows")
        return entries

    price = endpoint("price")
    if not {"usualPrice", "listings", "sold24h"}.issubset(price):
        raise ValueError("price fields")
    history = endpoint("history?days=7")
    asks = rows(history, "asking", {"day", "medianAsk", "hours", "listingHours"})
    sold = rows(history, "sold", {"day", "medianPrice", "itemsSold"})
    cutoff = datetime.fromisoformat(history["asOf"].replace("Z", "+00:00"))
    if cutoff.tzinfo is None:
        raise ValueError("missing UTC offset")
    today = cutoff.astimezone(timezone.utc).date().isoformat()
    listings = rows(endpoint("listings?limit=1"), "listings", {"price", "quantity", "seenAt"})
    return {
        "source": "Prices from HeneFM https://henefm.com/",
        "scopes": sorted(expected),
        "price_schema": "ok",
        "completed_utc_ask_days": len({r["day"] for r in asks if r["day"] < today}),
        "completed_utc_sale_days": len({r["day"] for r in sold if r["day"] < today}),
        "listing_schema": "ok" if listings else "empty sample",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--item", type=int, default=1082000)
    item = parser.parse_args().item
    if item <= 0:
        parser.error("Expected a positive item ID")
    warnings.simplefilter("error", getpass.GetPassWarning)
    stage = "hidden prompt"
    try:
        key = getpass.getpass("Replacement HeneFM app key (hidden): ").strip()
        if not key.startswith("hfm_app_") or not key.isascii() or not key.isprintable():
            sys.exit("Expected an application key.")
        opener = build_opener(NoRedirect())

        def fetch(path):
            nonlocal stage
            stage = path
            request = Request("https://henefm.com/api/v2/" + path, headers={
                "Authorization": "Bearer " + key, "User-Agent": "NXMarketResearch/1.0"
            })
            with opener.open(request, timeout=20) as response:
                return json.load(response)

        print(json.dumps(check(fetch, item), indent=2))
    except HTTPError as error:
        sys.exit(f"Stopped at {stage} (HTTP {error.code}). No retries.")
    except (ValueError, TypeError, KeyError, AttributeError, IndexError):
        sys.exit(f"Check scopes, quota or response format at {stage}.")
    except (OSError, EOFError, getpass.GetPassWarning):
        sys.exit(f"Connection or terminal unavailable at {stage}.")
    except Exception:
        sys.exit(f"Unexpected error at {stage}. Response withheld.")


if __name__ == "__main__":
    main()
