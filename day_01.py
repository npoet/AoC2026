import polars as pl

df = pl.read_csv("./data/day_01.txt")

top_three = (
    df
    .unpivot()
    .group_by("value")
    .len()
    .sort("len", descending=True)
    .head(3)
)

product = top_three[0] * top_three[1] * top_three[2]

if __name__ == "__main__":
    print(product)
