# Traffic Conflict and Illegal Movement Analysis near VIT Vellore

## 1. Introduction

Rapid urbanization and increasing vehicular demand have led to a rise in unsafe driving behaviors, particularly at busy intersections. Illegal movements such as signal violations, wrong-way driving, and unsafe turning maneuvers significantly contribute to traffic conflicts and potential crashes. Understanding these behaviors is essential for improving road safety and traffic management.

This study presents a data-driven analysis of traffic violations and conflict patterns over a simulated peak-hour period, with the objective of identifying high-risk time intervals and key contributing factors.

---

## 2. Objective

The primary objectives of this study are:

* To analyze the frequency and distribution of traffic violations
* To evaluate the relationship between different types of unsafe driving behavior
* To develop a composite risk score for identifying high-risk time intervals
* To determine the most dangerous periods based on observed patterns

---

## 3. Methodology

### 3.1 Data Generation

Traffic data was generated for a 3-hour period (17:00–20:00) at 5-minute intervals, resulting in 36 observations. The dataset simulates realistic traffic conditions with increased activity during peak hours.

### 3.2 Parameters Considered

The following categories of violations were analyzed:

* Illegal U-turns
* Signal jumping
* Wrong-way driving
* Near-miss conflicts

### 3.3 Risk Modeling

A weighted risk score was developed to quantify the severity of each time interval. The weights were assigned based on the relative danger of each violation type:

* U-Turn: 2
* Signal Jump: 3
* Wrong Way: 5
* Near Miss: 4

The composite risk score was computed as a weighted sum of all violations.

### 3.4 Data Analysis

The dataset was analyzed using Python libraries (pandas, matplotlib) to:

* Compute summary statistics
* Generate visualizations
* Perform correlation analysis
* Identify peak risk periods

---

## 4. Results and Analysis

### 4.1 Distribution of Violations

Signal violations were observed to be the most frequent category, followed by near-miss conflicts. Wrong-way movements, although less frequent, contributed significantly to risk due to their high severity.

### 4.2 Temporal Variation

Traffic violations exhibited a clear increasing trend during peak hours, indicating higher congestion and reduced compliance with traffic rules.

### 4.3 Risk Assessment

The computed risk scores revealed distinct high-risk intervals. The most dangerous time period was identified as:

17:30 - 17:45

This interval recorded the highest composite risk score, indicating a convergence of multiple unsafe behaviors.

### 4.4 Correlation Analysis

Correlation analysis showed a strong positive relationship between signal violations and near-miss conflicts, suggesting that signal non-compliance is a major contributor to unsafe interactions at intersections.

---

## 5. Key Insights

* Signal violations are the dominant unsafe behavior in the study area
* Peak traffic periods significantly increase the likelihood of conflicts
* Wrong-way driving, though less frequent, poses disproportionately high risk
* Risk is not evenly distributed but concentrated in specific time intervals

---

## 6. Recommendations

Based on the findings, the following measures are suggested:

* Enhanced enforcement during peak hours
* Installation of surveillance systems for detecting violations
* Improved road signage and lane markings
* Public awareness campaigns on traffic safety

---

## 7. Limitations

* The dataset is limited and may not fully capture real-world variability
* Behavioral assumptions may differ from actual driver patterns
* External factors such as weather and road conditions were not considered

---

## 8. Future Scope

Future work can focus on:

* Incorporating real-world observational data
* Using video analytics and sensor-based detection
* Applying machine learning models for predicting traffic conflicts
* Extending the study to multiple intersections

---

## 9. Conclusion

This study demonstrates the effectiveness of a data-driven approach in analyzing traffic violations and identifying high-risk periods. The integration of weighted risk modeling and correlation analysis provides meaningful insights into unsafe driving behavior. Such approaches can support better traffic management strategies and contribute to improved road safety outcomes.

---

## Author

Sukanya Ghosh
B.Tech Civil Engineering
VIT Vellore
