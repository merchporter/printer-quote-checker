"""Check a printer quote for missing costs and late delivery."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

REQUESTS = [
    [
        "/v1/order-checks",
        {
            "item": "cotton totes",
            "currency": "CAD",
            "quantity": 100,
            "unitCents": 950,
            "budgetCents": 110000,
            "setupCents": 5000,
            "neededBy": "2027-09-12",
            "shipDate": "2027-09-12"
        }
    ]
]


def summarize(responses):
    quote, = responses
    flags = [f["code"] for f in quote["flags"]]
    delivered = quote.get("deliveredCents")
    known = quote.get("knownCents")
    for value in (known, delivered):
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError("Expected non-negative integer cents")
    ready = (quote["status"] == "ready_for_review"
             and delivered is not None and not flags)
    return {
        "currency": quote["currency"],
        "known_cents": known,
        "delivered_cents": delivered,
        "questions": flags,
        "transit_risk": "ship_too_late" in flags,
        "next": "buyer review" if ready else "clarify with printer",
    }


def fetch(path, body):
    """Call a fixed public planning route, without sending local files."""
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json, text/event-stream",
               "User-Agent": "MerchPorter-Examples/1.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request("https://merchporter.com" + path, data=payload, headers=headers)
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def sample():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the fixed public example")
    args = parser.parse_args()
    try:
        data = [fetch(path, payload) for path, payload in REQUESTS] if args.live else sample()
        answer = summarize(data)
    except (ValueError, TypeError, OSError, KeyError, IndexError) as exc:
        parser.exit(1, f"Cannot evaluate the planning response ({type(exc).__name__}). Check the API schema or use the offline example.\n")
    print(json.dumps(answer, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
