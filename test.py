# Re-import required libraries
from scipy.stats import chisquare
import pandas as pd
import os
excel_path = os.path.join(os.getcwd(), 'data_sources', 'Customer_db.csv')
df = pd.read_csv(excel_path)
# Redefine expected distributions
expected_region_pct = {
    "Zone 1": 0.20,  # Northeast
    "Zone 2": 0.25,  # Midwest
    "Zone 3": 0.30,  # South
    "Zone 4": 0.25   # West
}

expected_age_pct = {
    "18-24": 0.15,
    "25-34": 0.25,
    "35-44": 0.25,
    "45-54": 0.20,
    "55+": 0.15
}

expected_job_pct = {
    "Managerial and Professional": 0.30,
    "Sales and Office": 0.25,
    "Service": 0.20,
    "Production": 0.15,
    "Other": 0.10
}

# 1. REGION TEST
region_keys = list(expected_region_pct.keys())
df_region = df[df['region'].isin(region_keys)]
observed_region_counts = df_region['region'].value_counts().reindex(region_keys, fill_value=0)
total_region = observed_region_counts.sum()
expected_region_counts = [p * total_region for p in expected_region_pct.values()]
region_result = chisquare(f_obs=observed_region_counts, f_exp=expected_region_counts)

# 2. AGE GROUP TEST
# age_keys = list(expected_age_pct.keys())
# df_age = df[df['agecat'].isin(['18-24', '25-34', '35-44', '45-54', '55-64', '>65'])]
# df_age['agecat_clean'] = df_age['agecat'].replace({'>65': '55+', '55-64': '55+'})
# observed_age_counts = df_age['agecat_clean'].value_counts().reindex(age_keys, fill_value=0)
# total_age = observed_age_counts.sum()
# expected_age_counts = [p * total_age for p in expected_age_pct.values()]
# age_result = chisquare(f_obs=observed_age_counts, f_exp=expected_age_counts)

# # 3. JOB CATEGORY TEST
# job_keys = list(expected_job_pct.keys())
# df_job = df[df['jobcat'].isin(job_keys)]
# observed_job_counts = df_job['jobcat'].value_counts().reindex(job_keys, fill_value=0)
# total_job = observed_job_counts.sum()
# expected_job_counts = [p * total_job for p in expected_job_pct.values()]
# job_result = chisquare(f_obs=observed_job_counts, f_exp=expected_job_counts)

# Output results
# {
#     "Region Test": {
#         "Observed": observed_region_counts.to_dict(),
#         "Chi2": round(region_result.statistic, 2),
#         "p-value": round(region_result.pvalue, 4)
#     },
#     "Age Group Test": {
#         "Observed": observed_age_counts.to_dict(),
#         "Chi2": round(age_result.statistic, 2),
#         "p-value": round(age_result.pvalue, 4)
#     },
#     "Job Category Test": {
#         "Observed": observed_job_counts.to_dict(),
#         "Chi2": round(job_result.statistic, 2),
#         "p-value": round(job_result.pvalue, 4)
#     }
# }
