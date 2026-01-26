Sex Eligibility and Exclusion in US Infectious Disease Clinical Trials (2000-2023)
===================================================================================

This repository contains the dataset and analysis code for the manuscript:
"Sex Eligibility and Exclusion in US Infectious Disease Clinical Trials (2000–2023): An Open Dataset"

FILES IN THIS REPOSITORY
-------------------------

1. sex_eligibility_infectious_disease_trials_2000-2023.csv **[PRIMARY DATASET]**
   The main dataset analyzed in the manuscript (1,313 phase 2-4 trials).
   - Rows: 1,313 trials (phase 2, 3, 4, and combinations)
   - Columns: NCT ID, trial title, dates, sex eligibility (gender_class), 
     sponsor type, phase, conditions, etc.
   - Sex eligibility values: "Both" (mixed-sex), "Female-only", "Male-only", "Unknown"
   - This is the filtered, analysis-ready dataset matching all manuscript statistics

2. merged_clinical_indicators_2025-05-01.csv **[EXTENDED DATASET]**
   Larger dataset with additional country-level indicators (1,825 trials).
   - Includes trials beyond phase 2-4 scope and additional demographic indicators
   - Used for exploratory analyses not reported in main manuscript
   - Contains HDI, gender inequality index, and other country-level variables

3. fig_combined_analysis.png **[UPDATED - JAN 2026]**
   Main figure showing sex eligibility patterns (Panel A: trends over time, Panel B: by sponsor).
   - Updated with "Mixed-Sex" terminology instead of "ALL"
   - High resolution (300 DPI) for publication

4. gender_disparity_analysis.py
   Python script for analyzing sex eligibility patterns in the dataset.
   Creates visualizations and summary statistics.

5. data_dictionary.xlsx
   Complete data dictionary describing all variables in the dataset.

6. enrollment_by_sex.png
   Figure showing enrollment patterns by sex eligibility category.

7. sex_by_funder.png
   Figure showing sex eligibility patterns by funding source.

8. country_level_female_percent.csv
   Country-level summary statistics for female participation.

9. Validation.txt
   Validation procedures and quality checks performed on the dataset.

USAGE
-----

To reproduce the analysis:

1. Install Python 3.12+ with required packages:
   pip install pandas numpy matplotlib seaborn scipy

2. Run the analysis script:
   python gender_disparity_analysis.py

Note: The script will read sex_eligibility_infectious_disease_trials_2000-2023.csv
and generate summary statistics and figures matching the manuscript.

DATA COLUMNS

Key columns in primary dataset:
- NCTId: ClinicalTrials.gov identifier
- gender_class: Sex eligibility ("Both", "Female-only", "Male-only", "Unknown")
- sponsor_type: Funding source ("Industry", "NIH", "Other")
- Phase: Trial phase (PHASE2, PHASE3, PHASE4, or combinations)
- start_year: Year trial started (2000-2023)
- Condition: Disease/condition being studied

DATA COLLECTION
---------------

Data were collected from ClinicalTrials.gov API v2 on May 1, 2025.
Inclusion criteria:
- Interventional trials
- Phases 2, 3, 4, or combinations (Phase 1/2, Phase 2/3)
- US-based locations
- Drug, biological, or vaccine interventions
- Infectious disease conditions
- Start dates between January 1, 2000 and December 31, 2023

CITATION
--------

If you use this dataset, please cite:

Stillwell RC. Sex Eligibility and Exclusion in US Infectious Disease Clinical 
Trials (2000–2023): An Open Dataset. Scientific Data. 2026. [DOI to be added]

Dataset DOI: [Zenodo DOI to be added]

LICENSE
-------

This dataset is licensed under CC-BY 4.0.

CONTACT
-------

For questions or issues, please contact:
R. Craig Stillwell, PhD
Email: craig.stillwell@gmail.com
