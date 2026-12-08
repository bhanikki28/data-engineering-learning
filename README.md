## Setting up Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

## Configure Code for VS

    Command + Shift + P -> Shell Commmand, install code
    Choose Interpreter to Python

## Pandas Notes

    - Import ( import pandas as pd )
    - to convert dictionary to dataframe
        pd.DataFrame(data)

    - Adding a new column to dataframe
        - txns['signed_amount'] = np.where(txns['type']=='debit' , -txns['amount'], txns['amount'])
