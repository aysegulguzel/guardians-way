# Tools

## risk_card_report.py

Turns a filled-in risk card into a readable one-page report, sorted so the highest risks come first.

```bash
pip install pyyaml
python tools/risk_card_report.py commons/cases/sweden-welfare-fraud.yaml > report.md
```

You can see the result in [`commons/cases/sweden-welfare-fraud-report.md`](../commons/cases/sweden-welfare-fraud-report.md).

The script is deliberately small. Over time, the tools here will grow into the hands-on part of the kit: re-running saved tests, comparing results with a baseline and flagging silent changes.

Licence: MIT.
