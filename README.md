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

## Machine Learning Libraries

    pip install scikit-learn matplotlib ( pandas and numpy already installed )
    pip install seaborn
    pip freeze > requirements.txt
