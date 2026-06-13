# Data Visualization

## Assignment 2: Good and Bad Data Visualization

### Requirements:

- Data visualizations are important tools for communication and convincing; we need to be able to evaluate the ways that data are presented in visual form to be critical consumers of information 
- To test your evaluation skills, locate two public data visualizations online, one good and one bad  
    - You can find data visualizations at https://public.tableau.com/app/discover or https://datavizproject.com/, or anywhere else you like! 
- For each visualization (good and bad):  
    - Explain (with reference to material covered up to date, along with readings and other scholarly sources, as needed) why you classified that visualization the way you did.
      ```
      **Visualization selected:** Our World in Data, “Life expectancy vs. GDP per capita.”

**Visualization link:** [Life expectancy vs. GDP per capita — Our World in Data](https://ourworldindata.org/grapher/life-expectancy-vs-gdp-per-capita)

![Life expectancy vs. GDP per capita](https://ourworldindata.org/grapher/life-expectancy-vs-gdp-per-capita.svg)

I classify this visualization as a good data visualization because it communicates a complex relationship clearly and transparently. First, the visual encoding is appropriate for the question. The chart uses GDP per capita on the x-axis and life expectancy on the y-axis, so viewers can directly examine the relationship between national income and health outcomes. This follows the design principle that position along a common scale is one of the clearest ways to communicate quantitative differences.

Second, the visualization has strong substantive quality. The title, axis labels, units, and data source are clearly provided, so the viewer knows what is being measured and where the data come from. Our World in Data also provides an interactive version of the chart and cites its data sources, including life expectancy and GDP data. This makes the visualization more transparent and trustworthy.

Third, the visualization supports storytelling. The viewer can see the general pattern that countries with higher GDP per capita tend to have higher life expectancy, while also noticing exceptions and variation between countries. The use of color and bubble size adds additional information without overwhelming the main message. The interactive features also help the viewer explore individual countries.


      ```
    - How could this data visualization have been improved?  
      ```
      This visualization could still be improved in two ways. First, the chart could more explicitly explain why GDP per capita is shown on a logarithmic scale, since some viewers may not immediately understand that design choice. Second, the visualization could include a few direct annotations for important outliers or representative countries, so the main story is easier to understand without relying only on hover interactions.

      
      ```

    ### Bad Visualization Example

**Visualization selected:** Fox News unemployment-rate chart, discussed by FlowingData.

**Visualization link:** [Fox News still makes awesome charts — FlowingData](https://flowingdata.com/2011/12/12/fox-news-still-makes-awesome-charts/)

I classify this visualization as a bad data visualization because it visually misrepresents the data. The most serious problem is that the chart shows the November unemployment rate of 8.6% as visually higher than the March rate of 8.8%, even though 8.6% is numerically lower. This creates a misleading impression of the trend and violates the basic principle that the visual position of data points should correspond to the values being represented.

Second, the chart has poor substantive quality. A viewer should be able to compare values accurately, but the design makes the unemployment rate decrease look like little or no decrease. This is problematic because data visualizations are not just decorative; they shape how people interpret evidence. A chart that reverses or distorts the relationship between values can persuade viewers toward a false conclusion.

Third, the chart creates unnecessary perceptual confusion. Instead of helping the viewer see the pattern in the data, it forces the viewer to check the printed numbers against the plotted positions. This increases cognitive load and reduces trust. In terms of graphical integrity, the visual effect shown in the graphic should be proportional to the actual change in the data. This chart fails that standard.

This visualization could be improved in several ways. First, the data should be replotted so that the vertical positions correctly match the unemployment rates. Second, the chart should use a clear y-axis with visible tick marks and a consistent scale. Third, the title and caption should neutrally describe the trend instead of encouraging a misleading interpretation. A simple line chart with correctly positioned points, labeled values, and a source note would communicate the same information much more honestly.
- Word count should not exceed (as a maximum) 500 words for each visualization (i.e. 
300 words for your good example and 500 for your bad example)

### Why am I doing this assignment?:

- This assignment ensures active participation in the course, and assesses the learning outcomes
* Apply general design principles to create accessible and equitable data visualizations
* Use data visualization to tell a story

### Rubric:

| Component               | Scoring   | Requirement                                                 |
|-------------------------|-----------|-------------------------------------------------------------|
| Data viz classification and justification | Complete/Incomplete | - Data viz are clearly classified as good or bad<br />- At least three reasons for each classification are provided<br />- Reasoning is supported by course content or scholarly sources |
| Suggested improvements  | Complete/Incomplete | - At least two suggestions for improvement<br />- Suggestions are supported by course content or scholarly sources |

## Submission Information

🚨 **Please review our [Assignment Submission Guide](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md)** 🚨 for detailed instructions on how to format, branch, and submit your work. Following these guidelines is crucial for your submissions to be evaluated correctly.

### Submission Parameters:
* Submission Due Date: `23:59 -  2026-06-09`
* The branch name for your repo should be: `assignment-2`
* What to submit for this assignment:
    * This markdown file (assignment_2.md) should be populated and should be the only change in your pull request.
* What the pull request link should look like for this assignment: `https://github.com/<your_github_username>/visualization/pull/<pr_id>`
    * Open a private window in your browser. Copy and paste the link to your pull request into the address bar. Make sure you can see your pull request properly. This helps the technical facilitator and learning support staff review your submission easily.

Checklist:
- [ ] Create a branch called `assignment-2`.
- [ ] Ensure that the repository is public.
- [ ] Review [the PR description guidelines](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md#guidelines-for-pull-request-descriptions) and adhere to them.
- [ ] Verify that the link is accessible in a private browser window.

If you encounter any difficulties or have questions, please don't hesitate to reach out to our team via our Slack. Our Technical Facilitators and Learning Support staff are here to help you navigate any challenges.
