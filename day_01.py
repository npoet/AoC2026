import polars as pl

df = pl.read_csv("./data/day_01.txt")

############
# PART ONE #
############

top_three = (
    df
    .unpivot()
    .group_by("value")
    .len()
    .sort("len", descending=True)
    .head(3)
)

product_top = top_three[0] * top_three[1] * top_three[2]

############
# PART TWO #
############

bottom_three = (
    df
    .unpivot()
    .group_by("value")
    .len()
    .sort("len", descending=False)
    .head(3)
)

product_bottom = bottom_three[0] * bottom_three[1] * bottom_three[2]


if __name__ == "__main__":
    print(product_top, product_bottom)
