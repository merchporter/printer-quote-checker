"""Check the recorded example and a changed buyer condition. No network access."""

from example import sample, summarize


def test_example():
    data = sample()
    out = summarize(data)
    assert out["known_cents"] == 100000 and out["currency"] == "CAD"
    assert out["delivered_cents"] is None
    assert out["transit_risk"] and "shipping" in out["questions"]
    data[0].update(flags=[], status="ready_for_review")
    assert summarize(data)["next"] == "clarify with printer"
    data[0]["deliveredCents"] = 108000
    assert summarize(data)["next"] == "buyer review"


if __name__ == "__main__":
    test_example()
    print("Checks passed.")
