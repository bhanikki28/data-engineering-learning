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

What "correlation" means (no maths)

Correlation answers one question: when one column goes up, what does the other column do?

Number Meaning Everyday example
+1 Go up together, perfectly Hours worked ↑ → pay ↑
+0.3 Tend to go up together, loosely Height ↑ → weight ↑ (usually)
0 No link at all Shoe size vs. credit score
−0.3 One up → other tends to go down Exercise ↑ → resting heart rate ↓
−1 Perfect opposite Fuel used ↑ → fuel left in tank ↓

## Accessor Methods

.str is a doorway (pandas calls it an accessor) that says "apply this string method to every row, one by one".
