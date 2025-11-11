# RSNA_PE_Preprocessing
Preprocessing and curation scripts for RSNA Pulmonary Embolism dataset
This repository contains the preprocessing and curation scripts used in our Scientific Data publication:
"A Curated and Standardized Clinical Dataset for Pulmonary Embolism Detection Enabling Explainable AI Development and Reproducible Research"

 #Overview
The script `preprocessing.py` performs the following steps:
- Loads the RSNA-STR PE detection challenge dataset
- Extracts 16 clinically relevant PE features
- Aligns exam-level and image-level annotations
- Standardizes Boolean and categorical variables
- Handles missing values as "NA"
- Performs one-hot encoding for PE location indicators
- Removes incomplete or corrupted studies
- Outputs a curated dataset ready for ML and explainable AI research

 #Files
 preprocessing.py – main preprocessing pipeline  


 #Usage
To run the preprocessing script:
```bash
preprocessing.py
