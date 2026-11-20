import duckdb
import numpy as np
import pandas as pd
import statsmodels.api as sm

conn = duckdb.connect("data/marketplace.duckdb", read_only = True)
query = open("sql/6_table_for_regression.sql").read()
data = conn.execute(query).df()
conn.close()

#The response variable and regressors
y = "log_price"
x = ["cond_2", "cond_3", "cond_4", "cond_5", "seller_pays_shipping", "desc_minimal", "desc_placeholder", "brand_unknown"]

#Demeaning the regressors
cols = [y] + x
category_means = data.groupby("category_id")[cols].transform("mean")
demeaned = data[cols] - category_means

#OLS
y_demeaned = demeaned[y]
x_demeaned = demeaned[x]

model = sm.OLS(y_demeaned, x_demeaned).fit(cov_type="cluster",
                                           cov_kwds={"groups": data["category_id"]})
print(model.summary())

#Model stats
CI = model.conf_int()
results = pd.DataFrame({
    "coef":             model.params,
    "std_dev":          model.bse,
    "p_value":          model.pvalues,
    "pct_effect":       (np.exp(model.params) - 1) * 100,
    "pct_low":          (np.exp(CI[0]) - 1) * 100,
    "pct_high":         (np.exp(CI[1]) - 1) * 100
})
print("\nEffects on price (% vs baseline, same category, other factors held constant):")
print(results.round(3).to_string())
print(f"\nWithin-category R²: {model.rsquared:.3f}")