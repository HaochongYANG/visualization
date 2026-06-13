# Visualization 1: Annual Toronto Public Library Card Registrations

**Dataset:** City of Toronto Open Data — Library Card Registrations  
**Dataset link:** https://open.toronto.ca/dataset/library-card-registrations/  
**Visualization file:** `visualization_1_python_annual_registrations.png`  
**Software used:** Python, pandas, and matplotlib  

![Annual Toronto Public Library Card Registrations](visualization_1_python_annual_registrations.png)

My intended audience is Toronto residents, Toronto Public Library staff, and municipal decision-makers who want a citywide view of public library engagement. The message I am trying to convey is how annual new library card registrations changed from 2012 to 2023. A line chart is appropriate because the key feature is time, and the viewer needs to see the direction and magnitude of change across years.

I considered several design principles. I used position on a common vertical scale to represent registrations, because it is easier to compare accurately than area or angle. I added a descriptive title, axis labels, year labels, source note, and direct annotations for the lowest year and the latest year. These annotations reduce cognitive load by guiding the viewer toward the main pattern without requiring them to inspect every point. I also avoided unnecessary decoration so that the plot focuses on the data story.

This visualization is reproducible because it is generated entirely from the raw CSV using `assignment_3_code.py`. The script reads the raw data, cleans the year and registration fields, aggregates registrations by year, and saves the chart as a PNG. Re-running the script with the same raw file will recreate the visualization.

I considered accessibility by using a simple chart type, readable text, grid lines, direct labels, and annotations. The message does not rely only on color; the line position, markers, axis labels, and text annotations all communicate the pattern.

The individuals and communities affected by this visualization include library users, branch staff, city planners, and residents who rely on library services. I included year and registrations because they directly answer the trend question. I excluded branch-level detail from this chart because adding all branch codes would distract from the citywide story. The underwater labour behind the visualization includes Toronto Public Library staff collecting registration data, City of Toronto Open Data staff publishing it, and the work of cleaning, aggregating, coding, designing, and documenting the final chart.
