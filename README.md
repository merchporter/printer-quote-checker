# Check a printer quote for missing costs and late delivery

A Winnipeg team needs 100 cotton totes by September 12. The printer quoted CAD 9.50 per bag and CAD 50 setup. Freight is blank. The printer plans to ship on September 12.

Use [MerchPorter](https://merchporter.com/) to turn the quote into questions the buyer can resolve before signing off. A blank freight line can change the budget decision, and a dispatch date alone cannot establish arrival.

## Try this with an agent

> Check the redacted tote quote in CAD. Tell me what we know, which costs are open and what arrival commitment I need from the printer. Keep the budget private.

## How it works

In the [quote checker](https://merchporter.com/check), keep one product and one currency per check. An agent with the [planning tools](https://merchporter.com/docs#check) can use `check_merch_order`. The sample uses `POST /v1/order-checks`.

- Encode unit price as `950`, setup as `5000` and the CAD 1,100 ceiling as `110000`. Amounts are integer cents.
- If the printer has not stated a freight charge, omit `shippingCents`. Sending zero asserts free shipping.
- Keep `neededBy` and `shipDate` separate. Record a confirmed arrival only when the shop supplies one.
- Review the quantity allowance, exact destination and any extra fees with the buyer.

## Run the example

Python 3.10 or later, standard library only. From the repository directory run the following commands.

```sh
python example.py
python test_example.py
```

The example returns CAD 1,000 in known costs. The remaining CAD 100 would have to cover every open charge. The delivered total is unknown, and the flags include `shipping` and `ship_too_late`. The buyer should ask for a firm freight amount and the latest guaranteed arrival.

## Reproduce the request

Run `python example.py --live` to send the fixed example below to `merchporter.com`. The default run reads `fixtures.json` offline. The live example requires no API key and makes no purchase.

```text
POST /v1/order-checks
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
```

For a different client, use the [tool finder](https://github.com/merchporter/merch-agent-tool-finder) to check that quote review is available. Share only redacted specifications with the service. A clean check still leaves final approval with the buyer.

---

Published by MerchPorter · Agent examples · 02 / 10 · API sample checked December 18, 2026. Offline data is illustrative.
