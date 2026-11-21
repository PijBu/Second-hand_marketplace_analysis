# What Determines the Price of a Second-Hand Item?

In this project, I analysed 1.48 million sold listings from Mercari, a second-hand marketplace in the US, using SQL (DuckDB) and Python. On these marketplaces, sellers choose the price themselves, which is not easy, especially for new sellers. So I wanted to find out what influences an item to sell for more or for less.

## Data

- Mercari Price Suggestion Challenge from Kaggle: https://www.kaggle.com/c/mercari-price-suggestion-challenge/data
- I only used `train.tsv` because it is the only file that has prices. The test files have the prices removed for the competition.
- Each listing has a name, condition (1-5), category, brand, price, who pays for shipping and a description.
- The data is not in this repository. To run the project, download `train.tsv` and put it in `data/raw/`.

## What I did

1. **Profiling** (`1_Profiling.py`) - looked at every column: types, missing values and distributions.
2. **Data quality checks** (`2_Data_quality.py`) - checked zero prices, placeholder descriptions and the category levels.
3. **Building tables** (`3_Table_building.py`) - split the data into three tables in a DuckDB database: `listing_table`, `category_table` and `brand_table`, connected by IDs. After building them, I checked that the row counts were correct and that the joins didn't lose or duplicate rows.
4. **SQL analysis** (`4_Data_analysis.py` and the `sql/` folder) - five questions, one query per file.
5. **Regression** (`5_Regression.py`) - a regression to check all the factors together.

## Data cleaning

- **874 listings had a price of 0.** I removed them, because a sold item cannot cost nothing.
- **42.7% of listings have no brand.** This is too much data to delete, so I grouped them as `unknown`. I first checked that no real brand is called "unknown".
- **82,489 listings had the placeholder description "No description yet"**, and many others only had short phrases like "New" or "NWT". I kept the original text and added a column `description_type` with the values `placeholder`, `minimal` and `real`.
- **Categories have three levels** (e.g. `Women/Tops & Blouses/Blouse`). 7 categories looked like they had more, but the extra slash was part of the last name (e.g. `Flight/Bomber`), so I took everything after the second slash as level 3.
- **6,327 listings have no category.** I kept them, but they are left out of the category analyses.
- **Prices are strongly right-skewed** (mean $26.75, median $17), so I used medians and log price.

## Comparing within categories

The first question showed that the category matters a lot for price, so comparing all items together can be misleading. Because of this, in most questions I used a **relative price**: the price of a listing divided by the median price of its own category. For example, 1.5 means the item sold 50% above what similar items usually sell for.

## Findings

### Prices by category

- At the top level, the medians only range from $12 to $21, while at the mid level they range from $6 to $44. This means that broad categories mix very different items.
- Electronics shows this well. Its median is $15, but Computers & Tablets and Cameras have a median of $40. The reason is that 43% of Electronics are cheap phone accessories with a median of $11.
- Women's items make up about 45% of all listings.
- Some categories are much harder to price because their prices are very spread out: Computers & Tablets, vintage bags, cameras, men's shoes and women's handbags.

### Price Analysis by Brand

- Luxury brands sell for the most compared to their category: David Yurman 12.8x, Christian Louboutin 7.0x, Tiffany & Co. 4.9x.
- Budget cosmetics and sportswear brands sell for about half of their category's median.
- Listings without a brand sell about 7% below the category median. But they make up over 40% of the listings, so they are partly compared to themselves, meaning the real gap is probably bigger. The regression later shows it is around 18%.

### Price Analysis by Condition

- The data confirms that 1 means new and 5 is the worst condition.
- Compared to new items in the same category, items sell about 8% lower in condition 2, 15% in condition 3, 33% in condition 4 and 42% in condition 5. So light wear only gives a small discount, while visible damage gives a big one.
- Condition 5 was interesting. By raw price, it was the most expensive group ($19), but compared to its category, it was the cheapest. Checking this, I found that 51% of condition 5 listings are electronics (against 8% of all listings), mostly broken phones, consoles and laptops. They sell much cheaper than working devices (phones $35 vs $65), but devices are expensive, which pushes the raw median up.
- Condition 5 only has 2,371 listings, so this estimate is the least precise.

### Price Analysis by Shipping

- When the seller pays for shipping, the median price is $14, and when the buyer pays, it is $20.
- The cheaper the item, the more often the seller pays for shipping: 68% of items under $10, but only about 35% above $50. This makes sense because shipping costs about the same for every item, so for a cheap item it would be a big part of the total price.
- Within categories, the gap gets smaller (about 19%) but does not disappear.
- In conclusion, sellers most likely choose free shipping because the item is cheap, not that free shipping makes the item cheaper.

### Price Analysis by Descriptions

- Listings with a minimal description sell about 7% below their category median, and listings with no description about 11% below.
- For real descriptions, price goes up with length until 250-500 characters (12% above the median) and then goes down a bit for very long descriptions. One possible reason is long, template-like descriptions from sellers who sell a lot of cheap items, but I did not test this.
- Sellers of more expensive items might just write more, so this does not prove that descriptions raise the price.

### Regression

To check all factors at once, I ran a regression of log price on condition, shipping, description type and missing brand, with category fixed effects.

- With 1,287 categories, adding a dummy for each one would need too much memory. Instead, I subtracted each category's mean from every variable (demeaning), which gives the same coefficients by the Frisch-Waugh-Lovell theorem.
- Standard errors are clustered by category, because listings in the same category are probably not independent.

Results, compared to similar items in the same category:

| Factor | Effect on price |
|---|---|
| Condition 2 / 3 / 4 / 5 (vs new) | -13% / -21% / -38% / -47% |
| Seller pays shipping | -24% |
| Minimal or no description (vs real) | about -13% to -14% |
| No brand | -18% |

- All SQL findings still hold when the other factors are taken into account.
- The model explains only 7% of the price differences within categories. This is expected because the biggest factor is which exact item is sold, and that is not in these variables.

## Possible recommendations

- Show sellers a typical price range for their category and condition, especially in categories where prices are very spread out.
- Encourage sellers to add a brand and a proper description.
- For cheap items, offer bundling, so buyers can buy several items with one shipping.

## Limitations

- All items in the data were sold, so I can only analyse the selling price, not whether an item sells.
- The data is from 2018 and from the US, so the results may be different for other markets.
- There is no information about time or sellers.

## How to run

```
pip install -r requirements.txt
```

Put `train.tsv` in `data/raw/` and run the scripts in order:

```
python 1_Profiling.py
python 2_Data_quality.py
python 3_Table_building.py
python 4_Data_analysis.py
python 5_Regression.py
```
