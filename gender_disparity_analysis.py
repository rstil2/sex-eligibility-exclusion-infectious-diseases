"""
gender_disparity_analysis.py

Data cleaning and visualization script for:
Sex Eligibility and Funder Type in US Infectious Disease Clinical Trials (2000–2023)

This script:
- Loads and cleans the dataset
- Harmonizes key variables (sex eligibility, funder group)
- Flags explicit pregnancy exclusion using NLP
- Removes enrollment outliers
- Generates summary statistics and key figures

Author: [Your Name]
Date: [YYYY-MM-DD]
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re
import os

# --------------------------
# 1. Load Data
# --------------------------
file_path = 'merged_clinical_indicators_2025-05-01.csv'  # Update filename as needed

try:
    df = pd.read_csv(file_path, low_memory=False)
    print(f"Loaded {len(df)} records from {file_path}")
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found. Please check the filename and path.")
    exit(1)

# --------------------------
# 2. Clean and Harmonize Key Variables
# --------------------------

# Harmonize 'Sex' column
if 'Sex' in df.columns:
    df['Sex'] = df['Sex'].astype(str).str.strip().str.upper()

# Harmonize 'Funder Type' to funder_group
funder_map = {
    'INDUSTRY': 'Industry',
    'NIH': 'Government',
    'FED': 'Government',
    'OTHER_GOV': 'Government',
    'NETWORK': 'Other',
    'INDIV': 'Other',
    'OTHER': 'Other'
}
if 'Funder Type' in df.columns:
    df['funder_group'] = df['Funder Type'].map(funder_map).fillna('Other')
else:
    df['funder_group'] = 'Other'

# --------------------------
# 3. Flag Explicit Pregnancy Exclusion (NLP)
# --------------------------

def flag_pregnancy_exclusion(text):
    if pd.isnull(text):
        return False
    pattern = re.compile(r'exclude.*pregnan|pregnan.*exclu|not.*pregnan', re.IGNORECASE)
    return bool(pattern.search(text))

if 'Eligibility Criteria' in df.columns:
    df['pregnancy_excluded'] = df['Eligibility Criteria'].apply(flag_pregnancy_exclusion)
elif 'text_blob' in df.columns:
    df['pregnancy_excluded'] = df['text_blob'].apply(flag_pregnancy_exclusion)
else:
    df['pregnancy_excluded'] = False

# --------------------------
# 4. Remove Outlier(s)
# --------------------------

if 'Enrollment' in df.columns:
    # Remove trials with enrollment > 10,000 (manual review threshold)
    before = len(df)
    df = df[df['Enrollment'].fillna(0).astype(float) <= 10000]
    after = len(df)
    print(f"Removed {before - after} outlier(s) with enrollment > 10,000.")

# --------------------------
# 5. Summary Statistics
# --------------------------

print("\nPregnancy Exclusion Flag Distribution:")
print(df['pregnancy_excluded'].value_counts())

print("\nFunder Group Distribution:")
print(df['funder_group'].value_counts())

print("\nTop 10 Countries by Trial Count:")
if 'iso3' in df.columns:
    print(df['iso3'].value_counts().head(10))

print("\nEnrollment Summary (All Trials):")
if 'Enrollment' in df.columns:
    print(df['Enrollment'].describe())

print("\nFemale-Only Trials Count:")
print((df['Sex'] == 'FEMALE').sum())

print("\nSex Category Distribution:")
print(df['Sex'].value_counts(dropna=False))

# --------------------------
# 6. Save Country-Level Summary
# --------------------------

if 'iso3' in df.columns:
    country_summary = (
        df.groupby('iso3')
        .agg(
            total_trials=('Sex', 'count'),
            female_trials=('Sex', lambda x: (x == 'FEMALE').sum()),
            female_percent=('Sex', lambda x: 100 * (x == 'FEMALE').sum() / len(x)),
            mean_enrollment=('Enrollment', 'mean')
        )
        .reset_index()
    )
    country_summary.to_csv('country_level_female_percent.csv', index=False)
    print("\nCountry-level summary saved to country_level_female_percent.csv")

# --------------------------
# 7. Create Visualizations
# --------------------------

# Barplot: Sex Eligibility by Funder Type
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='funder_group', hue='Sex', palette='viridis')
plt.title('Sex Eligibility by Funder Type (n={})'.format(len(df)))
plt.xlabel('Funder Type')
plt.ylabel('Number of Trials')
plt.legend(title='Sex Eligibility')
plt.tight_layout()
plt.savefig('sex_by_funder.png', dpi=300)
plt.show()

# Boxplot: Enrollment by Sex Eligibility
if 'Enrollment' in df.columns:
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='Sex', y='Enrollment', palette='viridis', showfliers=False)
    plt.title('Enrollment Distribution by Sex Eligibility')
    plt.xlabel('Sex Eligibility')
    plt.ylabel('Enrollment')
    plt.tight_layout()
    plt.savefig('enrollment_by_sex.png', dpi=300)
    plt.show()

print("\nFigures saved: sex_by_funder.png, enrollment_by_sex.png")

# --------------------------
# 8. Save Cleaned Dataset
# --------------------------
df.to_csv('clinical_trials_cleaned.csv', index=False)
print("\nCleaned dataset saved to clinical_trials_cleaned.csv")
