# Visualization 2: Top Branch Codes by Library Card Registrations

**Dataset:** City of Toronto Open Data — Library Card Registrations  
**Dataset link:** https://open.toronto.ca/dataset/library-card-registrations/  
**Visualization file:** `visualization_2_excel_top_branch_codes.png`  
**Workbook file:** `excel_top_branch_codes_chart.xlsx`  
**Software used:** Microsoft Excel-compatible workbook  

![Top Branch Codes by Library Card Registrations](visualization_2_excel_top_branch_codes.png)

My intended audience is Toronto Public Library staff, branch managers, and city service planners. The message I am trying to convey is that library card registrations in 2023 were concentrated among a small number of branch codes. This visualization complements the first chart: instead of showing change over time, it compares categories in the most recent year.

I used an Excel-compatible workbook to create this visualization. The workbook contains the raw data, an annual summary, a top-10 branch-code table, and a chart. A horizontal bar chart is appropriate because branch codes are categorical and the goal is ranking. Sorting the bars from highest to lowest makes the comparison easier, and limiting the display to the top 10 reduces cognitive load. I avoided a pie chart because it would make exact comparison between branches harder.

This visualization is partly reproducible. The data preparation is reproducible because `assignment_3_code.py` creates the summary CSV from the raw dataset. The Excel workbook also keeps the raw data and source table used for the chart, so another person can inspect how the visualization was produced. However, Excel chart formatting is less reproducible than a fully scripted Python chart because some layout and chart choices can be manual. This makes documentation and the saved workbook important.

I considered accessibility by using a simple bar chart, readable labels, direct values, and a clear title. The chart does not require viewers to interpret many colours or complex encodings. The branch code labels and registration values make the chart readable even if colour perception differs across viewers.

The individuals and communities affected by this visualization include library users, branch staff, neighbourhood residents, and city decision-makers. I included branch code and registration count because those fields directly support the ranking question. I excluded earlier years from this chart because the goal is a current-year comparison. I also used branch codes rather than inferred branch names because the raw dataset provides branch codes directly. The underwater labour behind this product includes data collection by library staff, open data publication, spreadsheet preparation, ranking, chart design, accessibility checks, and written interpretation.
