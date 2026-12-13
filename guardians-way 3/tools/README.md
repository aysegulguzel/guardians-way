# Tools

## library_check.py

Checks that every link between the risk taxonomy, the controls library, the testing library and the metrics catalogue is valid, and turns the risks you choose into an audit plan: the controls to check and the tests to run, with the evidence to keep and the ready-made metrics (from DeepEval, RAGAS, Fairlearn and others) that fit each test.

```bash
python tools/library_check.py                    # check the libraries
python tools/library_check.py --plan R-203 R-501 # plan for prompt injection and overreliance
```

No extra packages needed.

## risk_card_report.py

Turns a filled-in risk card into a readable one-page report, sorted so the highest risks come first.

```bash
pip install pyyaml
python tools/risk_card_report.py commons/cases/sweden-welfare-fraud.yaml > report.md
```

You can see the result in [`commons/cases/sweden-welfare-fraud-report.md`](../commons/cases/sweden-welfare-fraud-report.md).

The script is deliberately small. Over time, the tools here will grow into the hands-on part of the kit: re-running saved tests, comparing results with a baseline and flagging silent changes.

Licence: MIT.
