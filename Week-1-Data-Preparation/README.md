# YuvaIntern HR Data Cleaning (`YuvaIntern-HR-Data-Cleaning`)

## Project Objective
Clean, validate, and document a synthetic Human Resources dataset (`HR_Dataset_Raw.csv`) into an analysis-ready asset while preserving data integrity through explicit audit flags (`Data_Quality_Flag`) instead of silent assumptions.

## Dataset Details
- **Source:** Synthetic HR dataset (`HR_Dataset_Raw.csv`) — *verify before public upload that no real employee data is present.*
- **Raw Shape:** 525 rows × 19 columns (15 exact duplicates, 25 duplicate `Employee_ID` rows to drop, 605 missing cells)
- **Cleaned Shape:** 500 unique employee records × 20 columns (incl. `Data_Quality_Flag`)

## Tools Used
- Python 3, Pandas, NumPy, Regular Expressions (`re`)
- Jupyter Notebook (`HR_Data_Cleaning_Pipeline.ipynb`)
- Microsoft Excel / OpenPyXL (`HR_Dataset_Cleaned_Final.xlsx`)
- Matplotlib (`HR_Data_Cleaning_Report_Final.docx` visuals)

## Repository Structure
```text
YuvaIntern-HR-Data-Cleaning/
├── README.md
├── HR_Data_Cleaning_Pipeline.ipynb
├── HR_Dataset_Cleaned_Final.csv
├── HR_Dataset_Cleaned_Final.xlsx
└── HR_Data_Cleaning_Report_Final.docx
