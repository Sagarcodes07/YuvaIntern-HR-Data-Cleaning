# Week 3 – Data Visualization & HR Reporting

## Project Overview

This project focuses on converting the statistical findings from Week 1 (Data Preparation) and Week 2 (Statistical Analysis) into an interactive HR Analytics Dashboard and a detailed report.

The objective is to present important workforce metrics, employee attrition patterns, compensation trends, and performance insights in a clear and user-friendly format for HR decision-making.

**Project Details**
- **Project:** HR Analytics & Workforce Insights Dashboard
- **Internship:** YuvaIntern – HR Data Analytics
- **Week:** 3 – Data Visualization & Reporting
- **Dataset:** 500 employee records
- **Dashboard Technology:** HTML, CSS, JavaScript and Inline SVG
- **Report Format:** DOCX and PDF

## Project Deliverables

| File | Description |
|---|---|
| `HR_Analytics_Dashboard_Week3.html` | Interactive offline HR dashboard |
| `HR_Data_Visualization_Report_Week3.docx` | Detailed project report |
| `HR_Data_Visualization_Report_Week3.pdf` | PDF version of the report |
| `HR_Dataset_Cleaned.csv` | Cleaned dataset used for analysis, if included |

## Dashboard Features

The dashboard includes four interactive filters:

- Department
- Work Mode
- Employment Type
- Location

It also provides a Reset Filters option. KPI cards, charts, and the department summary table update based on the selected filters.

### Key Performance Indicators (KPIs)

- Total Headcount
- Overall Attrition Rate
- Average and Median Salary
- Average Satisfaction Score
- Average Performance Score
- Annual Hiring Count (2026)

### Visualizations

**1. Attrition Rate by Department**

Compares employee exit percentages across departments against the overall attrition rate.

**2. Satisfaction & Performance: Active vs. Exited Employees**

Compares average satisfaction and performance scores between retained and exited employees.

**3. Salary Range (IQR) & Median by Department**

Displays the middle 50% salary range (Q1–Q3) and median salary for each department.

**4. Annual Hiring Trend (2015–2026)**

Highlights yearly hiring patterns and the increase in hiring during 2026.

**5. Training Hours vs. Performance Score**

Uses a scatter plot and linear trend line to examine the relationship between annual training hours and employee performance. It also displays a live Pearson correlation value.

## Key Findings

- Overall employee attrition is 15.4% (77 out of 500 employees).
- Finance has the highest departmental attrition rate at 26.7%.
- Employees who exited had lower average satisfaction (2.84) compared with retained employees (3.65).
- Average performance was 2.55 among exited employees compared with 3.33 among retained employees.
- Engineering has the highest median salary among the departments.
- A total of 126 employees were hired in 2026.
- Training hours show a near-zero Pearson correlation with performance scores (r = -0.017).

## Tools & Technologies Used

- HTML – Dashboard structure
- CSS – Styling and responsive layout
- JavaScript – Interactive filters and calculations
- Inline SVG – Data visualizations
- Microsoft Word – Detailed reporting
- PDF – Final report format

## How to Run the Dashboard

1. Download `HR_Analytics_Dashboard_Week3.html`.
2. Open the file using any modern web browser.
3. Use the dropdown filters to explore workforce metrics.
4. Click Reset Filters to restore the complete dataset view.

The dashboard works offline and does not require external network connections.

## Data Limitations

- The dataset represents a simulated HR snapshot rather than verified company payroll records.
- Missing values were handled during Week 1 data preparation using grouped-median imputation.
- Negative salary values were treated as possible sign errors during cleaning and converted using absolute values.
- Statistical associations do not establish cause-and-effect relationships.
- The results should be interpreted within the limitations of the dataset.

## HR Recommendations

- Conduct regular employee satisfaction pulse checks.
- Investigate retention risks in the Finance department.
- Introduce structured 30-60-90 day onboarding for new employees.
- Evaluate training effectiveness through role-specific skill assessments rather than training hours alone.

## Conclusion

This project demonstrates how data preparation and statistical analysis can be transformed into meaningful visual insights for HR decision-making.

The interactive dashboard allows users to explore workforce trends, while the accompanying report explains the visualization choices, key findings, limitations, and practical recommendations.

---

**Prepared by:** Sagar  
**Course:** Bachelor of Computer Applications (BCA)  
**Institution:** GGNIMT, Ludhiana  
**Project:** YuvaIntern HR Data Analytics – Week 3
