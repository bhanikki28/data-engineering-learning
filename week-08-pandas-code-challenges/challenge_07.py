import pandas as pd

sales = pd.DataFrame({
    "month":    ["Jan", "Jan", "Jan", "Feb", "Feb", "Feb", "Mar", "Mar", "Mar", "Mar"],
    "city":     ["Melbourne", "Sydney", "Melbourne", "Sydney", "Melbourne", "Brisbane",
                 "Melbourne", "Sydney", "Brisbane", "Sydney"],
    "product":  ["loan", "card", "card", "loan", "loan", "card", "card", "loan", "loan", "card"],
    "amount":   [500, 120, 80, 650, 400, 90, 150, 700, 300, 110],
})

pivot = sales.pivot_table(
    index="city",
    columns="month",
    values="amount",
    aggfunc="sum",
    fill_value=0
)

print(pivot)

pivot_amount = sales.pivot_table(
    index="city",
    columns="month",
    values="amount",
    aggfunc="sum",
    fill_value=0,
)[["Jan", "Feb", "Mar"]]

print(pivot_amount)

pivot_count = sales.pivot_table(
    index="product",
    columns="city",
    values="amount",
    aggfunc="count",
    fill_value=0,
)
print(pivot_count)
print(pivot_amount["Mar"].idxmax())   # which city has the highest March total
print(pivot_amount["Mar"].max())      # how much