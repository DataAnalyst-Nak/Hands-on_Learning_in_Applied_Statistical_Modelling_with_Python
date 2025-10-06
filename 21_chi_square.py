import os
import pandas as pd
import scipy.stats as stats

# Load the dataset
# excel_path = os.path.join(os.getcwd(), 'data_sources', 'insurance_claims.xlsx')
# df = pd.read_excel(excel_path)

excel_path = os.path.join(os.getcwd(), 'data_sources', 'demo.csv')
df = pd.read_csv(excel_path)

def chi_square_model(question, col1, col2, msg):
    print("-"*100)
    print("Question: {}".format(question))
    # Create a Contingency Table
    contingency_table = pd.crosstab(col1, col2)
    # print(contingency_table)
    # Perform the Chi-square Test
    chi2_statistic, p_value, degrees_of_freedom, expected = stats.chi2_contingency(contingency_table)

    # Choose a Significance Level (Alpha)
    alpha = 0.05

    # Interpret the Results
    if p_value < alpha:
        print (f"Reject the null hypothesis. There is a significant relationship between {msg}.")
    else:
        print (f"Fail to reject the null hypothesis. There is no significant relationship between {msg}. ")

    # Print the Chi-square Statistic, p-value, and Degrees of Freedom
    print (f"Chi-Square Statistic: {chi2_statistic}")
    print (f"P-Value: {p_value}")
    print (f"Degrees of Freedom: {degrees_of_freedom}")


if __name__ == '__main__':
    os.system("cls")
    # chi_square_model("Does the gender of a claimant influence the likelihood of the claim being fraudulent?", df['gender'], df['fraudulent'], "Gender and fraudulent")
    # chi_square_model("Does a person’s marital status (e g single, married) relate to the type of claim they submit?", df['marital'], df['claim_type'], "Marital Status and Claim Type")
    chi_square_model("Does the gender influence the income category?", df['gender'], df['inccat'], "Gender and Income Category")