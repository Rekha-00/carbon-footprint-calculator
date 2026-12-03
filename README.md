# 🌱 Personal Carbon Calculator

A Streamlit web app that estimates a person's yearly carbon footprint (in tonnes of CO2) from four everyday inputs: daily commute, monthly electricity use, daily meals and weekly waste. It uses India-specific emission factors and shows where the emissions come from.

**Live app:** [add your .streamlit.app link here]

![App screenshot](screenshot.png)

## Features
- Inputs for daily commute distance (km), monthly electricity use (kWh), meals per day and weekly waste (kg)
- Yearly emissions for each category and a total, in tonnes of CO2
- A bar chart showing where your emissions come from
- A line naming your largest source and its share of the total
- A comparison with the India per-capita average
- An expandable section listing every emission factor with its source

## How it works
1. Each input is converted to a yearly amount:
   - commute: km per day x 365
   - electricity: kWh per month x 12
   - diet: meals per day x 365
   - waste: kg per week x 52
2. Each yearly amount is multiplied by its emission factor (kg CO2 per unit).
3. The results are converted to tonnes (divided by 1000) and rounded to 2 decimal places.
4. The total is the sum of the four categories.

## Emission factors and sources
| Category | Factor | Source |
|---|---|---|
| Transportation | 0.14 kg CO2 per km | India GHG Program, *India Specific Road Transport Emission Factors* (2015): petrol hatchback under 1400 cc, 130 g/km plus 8% real-world uplift |
| Electricity | 0.675 kg CO2 per kWh | Central Electricity Authority, *CO2 Baseline Database for the Indian Power Sector*, Version 22.0 (August 2026): all-India weighted average, FY2025-26 |
| Diet | 0.81 kg CO2 per meal | Derived from Green et al. (2018), *Science of the Total Environment*: 2.42 kg CO2e per person per day, divided by 3 meals |
| Waste | 0.64 kg CO2 per kg | US EPA, *Emission Factors for Greenhouse Gas Inventories* (2024): landfilled mixed waste, converted to per kg. Approximate, not India-specific |

**India per-capita average:** 2.19 tonnes CO2 per person in 2025 (territorial CO2). Source: Our World in Data, India country profile.

## Example
Inputs: 10 km per day, 150 kWh per month, 3 meals per day, 5 kg waste per week.

| Category | Calculation | Result |
|---|---|---|
| Transportation | 10 x 365 x 0.14 / 1000 | 0.51 t |
| Electricity | 150 x 12 x 0.675 / 1000 | 1.22 t |
| Diet | 3 x 365 x 0.81 / 1000 | 0.89 t |
| Waste | 5 x 52 x 0.64 / 1000 | 0.17 t |
| **Total** | sum of the rounded values | **2.79 t CO2 per year** |

## Project structure
```
app.py             the Streamlit app
requirements.txt   Python dependencies
README.md          this file
```

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```
The app opens at http://localhost:8501.

## Deploy
The app is deployed on Streamlit Community Cloud from this repository (branch `main`, file `app.py`).

## Limitations
- This is a simple estimate that uses fixed average factors. It is not a certified carbon audit.
- The transport factor is for an average petrol hatchback, not for two-wheelers, buses or trains.
- The diet factor assumes 3 meals a day and comes from a 2018 study.
- The waste factor comes from US data because I found no India-specific per-kg figure.
- Each category is rounded to 2 decimal places before the total is added, so the total can differ by a hundredth from an exact sum.

## Built with
Python, Streamlit, pandas

## Author
Rekha Kumari ([LinkedIn](https://www.linkedin.com/in/rekha-kumari-299771328) | [GitHub](https://github.com/Rekha-00))
