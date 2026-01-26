Sex Eligibility and Exclusion in US Infectious Disease Clinical Trials (2000-2023)
===================================================================================

This repository contains the dataset and analysis code for the manuscript:
"Sex Eligibility and Exclusion in US Infectious Disease Clinical Trials (2000–2023): An Open Dataset"

FILES IN THIS REPOSITORY
-------------------------

1. merged_clinical_indicators_2025-05-01.csv
   Primary dataset containing all clinical trial records with sex eligibility 
   classifications, sponsor information, and trial characteristics.
   - Rows: 1,313 phase 2-4 infectious disease trials
   - Columns: NCT ID, trial title, dates, sex eligibility, sponsor type, etc.
   - Date stamp (2025-05-01) indicates extraction date from ClinicalTrials.gov

2. gender_disparity_analysis.py
   Python script for analyzing sex eligibility patterns in the dataset.
   Creates visualizations and summary statistics.

3. data_dictionary.xlsx
   Complete data dictionary describing all variables in the dataset.

4. enrollment_by_sex.png
   Figure showing enrollment patterns by sex eligibility category.

5. sex_by_funder.png
   Figure showing sex eligibility patterns by funding source.

6. country_level_female_percent.csv
   Country-level summary statistics for female participation.

7. Validation.txt
   Validation procedures and quality checks performed on the dataset.

USAGE
-----

To reproduce the analysis:

1. Install Python 3.12+ with required packages:
   pip install pandas numpy matplotlib seaborn scipy

2. Run the analysis script:
   python gender_disparity_analysis.py

Note: The script will read merged_clinical_indicators_2025-05-01.csv 
and generate summary statistics and figures.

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
