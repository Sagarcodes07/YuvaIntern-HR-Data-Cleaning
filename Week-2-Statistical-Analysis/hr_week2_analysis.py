"""
Week 2: HR Statistical Analysis & Trend Identification
Dataset: HR_Dataset_Cleaned.csv (500 unique employees, prepared in Week 1)
Author: [Your Name]
"""

import pandas as pd
import numpy as np
from scipy import stats

# 1. Load cleaned dataset from Week 1
df = pd.read_csv("HR_Dataset_Cleaned.csv")
print("Dataset shape:", df.shape)

num_cols = [
    "Age",
    "Tenure_Years",
    "Salary_INR",
    "Performance_Score",
    "Satisfaction_Score",
    "Training_Hours",
]

# 2. Descriptive Statistics + Shapiro-Wilk Normality Test
print("\n=== DESCRIPTIVE STATISTICS ===")
for col in num_cols:
    s = df[col]
    q1, med, q3 = s.quantile([0.25, 0.5, 0.75])
    iqr = q3 - q1
    lb, ub = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    outliers = int(((s < lb) | (s > ub)).sum())
    sw_stat, sw_p = stats.shapiro(s)
    print(
        f"{col:18s} | mean={s.mean():,.2f} | median={med:,.2f} | std={s.std():,.2f} "
        f"| IQR={iqr:,.2f} | skew={s.skew():.3f} | SW_p={sw_p:.4g} | IQR_outliers={outliers}"
    )

# 3. Department-wise Summary
print("\n=== DEPARTMENT SUMMARY ===")
dept_summary = df.groupby("Department").agg(
    Count=("Employee_ID", "count"),
    Avg_Salary=("Salary_INR", "mean"),
    Median_Salary=("Salary_INR", "median"),
    Avg_Perf=("Performance_Score", "mean"),
    Avg_Sat=("Satisfaction_Score", "mean"),
    Attrition_Rate_Pct=("Attrition", lambda x: (x == "Yes").mean() * 100),
)
print(dept_summary.round(2))

# 4. Correlation Analysis (Performance vs. Other Numeric Metrics)
print("\n=== CORRELATION WITH PERFORMANCE SCORE ===")
for col in ["Satisfaction_Score", "Tenure_Years", "Salary_INR", "Age", "Training_Hours"]:
    r, p = stats.pearsonr(df["Performance_Score"], df[col])
    rho, sp = stats.spearmanr(df["Performance_Score"], df[col])
    print(f"Performance vs {col:18s} | Pearson r={r:+.4f} (p={p:.4g}) | Spearman rho={rho:+.4f} (p={sp:.4g})")

# 5. Two-Group Hypothesis Tests (Welch's t-test + Mann-Whitney U)
print("\n=== ATTRITION TESTS (YES vs NO) ===")
for col in num_cols:
    g_yes = df.loc[df["Attrition"] == "Yes", col]
    g_no = df.loc[df["Attrition"] == "No", col]
    t_stat, t_p = stats.ttest_ind(g_yes, g_no, equal_var=False)
    u_stat, u_p = stats.mannwhitneyu(g_yes, g_no, alternative="two-sided")
    print(f"{col:18s} | Yes={g_yes.mean():,.2f} vs No={g_no.mean():,.2f} | t={t_stat:.2f} (p={t_p:.4g}) | U_p={u_p:.4g}")

print("\n=== PROMOTION TESTS (YES vs NO) ===")
for col in ["Performance_Score", "Tenure_Years", "Salary_INR", "Satisfaction_Score", "Training_Hours"]:
    g_yes = df.loc[df["Promotion_Last_3Yrs"] == "Yes", col]
    g_no = df.loc[df["Promotion_Last_3Yrs"] == "No", col]
    t_stat, t_p = stats.ttest_ind(g_yes, g_no, equal_var=False)
    print(f"{col:18s} | Yes={g_yes.mean():,.2f} vs No={g_no.mean():,.2f} | t={t_stat:.2f} (p={t_p:.4g})")

# 6. One-Way ANOVA & Kruskal-Wallis (Salary across Departments)
print("\n=== ANOVA: SALARY BY DEPARTMENT ===")
groups = [g["Salary_INR"].values for _, g in df.groupby("Department")]
f_stat, f_p = stats.f_oneway(*groups)
h_stat, h_p = stats.kruskal(*groups)
print(f"F={f_stat:.2f} (p={f_p:.4g}) | Kruskal H={h_stat:.2f} (p={h_p:.4g})")

# 7. Chi-Square Test of Independence (Categories vs Attrition)
print("\n=== CHI-SQUARE TESTS VS ATTRITION ===")
for cat in ["Department", "Promotion_Last_3Yrs", "Location", "Work_Mode", "Employment_Type", "Gender"]:
    ct = pd.crosstab(df[cat], df["Attrition"])
    chi2, p_val, dof, _ = stats.chi2_contingency(ct)
    print(f"{cat:20s} | chi2={chi2:.2f} | df={dof} | p={p_val:.4g}")