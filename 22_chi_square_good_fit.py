from scipy.stats import chisquare
import pandas as pd
import numpy as np
import os

excel_path = os.path.join(os.getcwd(), 'data_sources', 'Customer_db.csv')
df = pd.read_csv(excel_path)

# Define conditions
conditions = [
    (df['age'] >= 18) & (df['age'] <= 24),
    (df['age'] >= 25) & (df['age'] <= 34),
    (df['age'] >= 35) & (df['age'] <= 44),
    (df['age'] >= 45) & (df['age'] <= 54),
    (df['age'] >= 55)
]
df['Age Range'] = np.select(condlist=conditions, choicelist=["18-24", "25-34", "35-44", "45-54", "55+"], default="Unknown")

# Define conditions
job_cat_list = ['Managerial and Professional', 'Sales and Office', 'Service', 'Precision Production, Craft, Repair', 'Other']
conditions = [
    df['jobcat'] == job_cat_list[0],
    df['jobcat'] == job_cat_list[1],
    df['jobcat'] == job_cat_list[2],
    df['jobcat'] == job_cat_list[3]
]
df['job'] = np.select(condlist=conditions, choicelist=job_cat_list[:-1], default=job_cat_list[-1])

expected_region = {
"Zone 1": 0.20,  # Northeast    
"Zone 2": 0.25,  # Midwest
"Zone 3": 0.30,  # South
"Zone 4": 0.25   # West
}

expected_age = {
    "18-24": 0.15,
    "25-34": 0.25,
    "35-44": 0.25,
    "45-54": 0.20,
    "55+": 0.15
}

expected_job = {
    "Managerial and Professional": 0.30,
    "Sales and Office": 0.25,
    "Service": 0.20,
    "Precision Production, Craft, Repair": 0.15,
    "Other": 0.10
}


expected_marital = {
    "Married": 0.5,
    "Unmarried": 0.5
}


def chi_square_model(index, question, msg, df, col, expected_key):
    print("-"*30 + f"  Plan: {index}. {col.title()}  " + "-"*30)
    print(f"Expectation: {msg}")
    print("Question   : {}".format(question))

    keys = list(expected_key.keys())
    df = df[df[col].isin(keys)]
    observed_data = df[col].value_counts().reindex(keys, fill_value=0)
    # print("observed_data Data: \n\n",observed_data)
    total_sample_size = observed_data.sum()
    # print("total_sample_size Data: \n\n",total_sample_size)
    expected_data = [expected_prop_value * total_sample_size for expected_prop_value in expected_key.values()]
    # print("Expected Data: \n\n",expected_data)
    chi_square_statistic, p_value = chisquare(f_obs=observed_data, f_exp=expected_data)
    degrees_of_freedom = len(observed_data) - 1

    # Choose a Significance Level (Alpha)
    alpha = 0.05

    # Print the Chi-square Statistic, p-value, and Degrees of Freedom
    print (f"Chi-Square Statistic: {chi_square_statistic}")
    print (f"P-Value             : {p_value}")
    print (f"Degrees of Freedom  : {degrees_of_freedom}")

    # Interpret the Results
    if p_value < alpha:
        print (f"Reject the null hypothesis. The observed distribution does not match the expected distribution.")
    else:
        print (f"Fail to reject the null hypothesis. The observed distribution matches the expected distribution.")


if __name__ == '__main__':
    os.system("cls")
    chi_square_model(1, "Do our numbers match what we expect?", "We expect customers to be spread across regions like this: Northeast (20%), Midwest (25%), South (30%), West (25%).", df, col='region', expected_key=expected_region)
    chi_square_model(2, "Are we right?", "We think customer ages will follow this pattern: 18-24 (15%), 25-34 (25%), 35-44 (25%), 45-54 (20%), 55+ (15%).", df, col='Age Range', expected_key=expected_age)
    chi_square_model(3, "Does it match?", "We expect jobs to be split like this: Managerial & Professional (30%), Sales & Office (25%), Service (20%), Production (15%), Other (10%).", df, col='job', expected_key=expected_job)
    chi_square_model(4, "Does it match the national average?", "About 50% of people nationwide are married.", df, col='marital', expected_key=expected_marital)