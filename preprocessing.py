import pandas as pd
import numpy as np


data = pd.read_csv("PE-dataset.csv")


clinical_features = [
    "pe_present_on_image", "negative_exam_for_pe",
    "leftsided_pe", "rightsided_pe", "central_pe",
    "chronic_pe", "acute_and_chronic_pe",
    "rv_lv_ratio_gte_1", "rv_lv_ratio_lt_1",
    "qa_motion", "qa_contrast", "flow_artifact",
    "true_filling_defect_not_pe", "indeterminate"
]

identifiers = ["StudyInstanceUID", "SeriesInstanceUID", "SOPInstanceUID"]


available_cols = [col for col in identifiers + clinical_features if col in data.columns]
data = data[available_cols]
data["exam_pe_positive"] = np.where(data["negative_exam_for_pe"] == 0, 1, 0)


data.loc[data["exam_pe_positive"] == 0, ["leftsided_pe", "rightsided_pe", "central_pe",
                                         "chronic_pe", "acute_and_chronic_pe"]] = np.nan


bool_cols = [col for col in clinical_features if col in data.columns]
for col in bool_cols:
    data[col] = data[col].astype("category")
    data[col] = data[col].cat.codes.replace(-1, np.nan)  # Encode NaN as missing


data = data.fillna("NA")
if "rv_lv_ratio_gte_1" in data.columns:
    invalid_rows = data[(data["rv_lv_ratio_gte_1"] < 0) | (data["rv_lv_ratio_gte_1"] > 1)]
    if len(invalid_rows) > 0:
        print(f"Warning: {len(invalid_rows)} rows have out-of-range RV/LV ratio values.")


categorical_fields = ["leftsided_pe", "rightsided_pe", "central_pe"]
data = pd.get_dummies(data, columns=categorical_fields, drop_first=False)


data = data.dropna(subset=["StudyInstanceUID"])
data = data[~data["StudyInstanceUID"].duplicated()]


data["StudyInstanceUID"] = data["StudyInstanceUID"].astype(str)
data["SeriesInstanceUID"] = data["SeriesInstanceUID"].astype(str)
data.to_csv("curated_dataset.csv", index=False)
print("Preprocessing complete. Output saved to 'curated_dataset.csv'.")
