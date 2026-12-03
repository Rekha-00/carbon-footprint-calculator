import streamlit as st
import pandas as pd 

EMISSION_FACTORS = {
    "India": {
        "Transportation": 0.14, #kgCO2/km (average petrol hatchback)
        "Electricity": 0.675, #kgCO2/kWh (CEA, FY2025-26)
        "Diet": 0.81, #kgCO2/meal, #(2.42 kgCO2e/day divided by 3 meals)
        "Waste": 0.64 #kgCO2/kg (US EPA landfilled mixed waste, approximate)
    }
}


st.set_page_config(layout="wide", page_title="Personal Carbon Calculator App", page_icon="🌱")

st.title("Personal Carbon Calculator App")

#User inputs
st.subheader("🌏 Your Country")
country = st.selectbox("Select country", ["India"])

col1, col2 = st.columns(2)

with col1:
    st.subheader("🚗 Daily commute distance (in km)")
    distance = st.slider("Distance", 0.0, 100.0, key= "distance_input")


    st.subheader("💡Monthly Electricity Consumption(in kWh)")
    electricity = st.slider("Electricity", 0.0, 1000.0, key= "electricity_input")

with col2:
    st.subheader("🥗 Daily meals consumed")
    meals = st.number_input("Meals", 0, key= "meals_input")

    st.subheader("🗑️ Weekly waste generated (in kg)")
    waste = st.slider("Waste", 0.0, 100.0, key= "waste_input")

#Normalize inputs
if distance > 0:
    distance = distance * 365 #convert daily distance to yearly

if electricity > 0:
    electricity = electricity * 12 #convert monthly electricity to yearly

if meals > 0:
    meals = meals * 365 #convert daily meals to yearly

if waste > 0:
    waste = waste * 52 #convert weekly waste to yearly

#calculate carbon emissions
transportation_emissions =  distance * EMISSION_FACTORS[country]["Transportation"]
electricity_emissions = electricity * EMISSION_FACTORS[country]["Electricity"]
diet_emissions = meals * EMISSION_FACTORS[country]["Diet"]
waste_emissions = waste * EMISSION_FACTORS[country]["Waste"]


transportation_emissions = round(transportation_emissions / 1000, 2) #converts emissions to tonnes and rounds off to 2 decimal places
electricity_emissions = round(electricity_emissions / 1000, 2) #converts emissions to tonnes and rounds off to 2 decimal places
diet_emissions = round(diet_emissions / 1000, 2) #converts emissions to tonnes and rounds off to 2 decimal places
waste_emissions = round(waste_emissions / 1000, 2) #converts emissions to tonnes and rounds off to 2 decimal places


#converts emissions to tonnes and rounds off to 2 decimal places
total_emissions = round(
    
    transportation_emissions + electricity_emissions + diet_emissions + waste_emissions, 2
    

)

if st.button("Calculate Carbon Emissions"):

    #display results
    st.header("Results")

    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Carbon Emission by categories")
        st.info(f"🚗 Transportation: {transportation_emissions} tonnes CO2 per year")
        st.info(f"💡 Electricity: {electricity_emissions} tonnes CO2 per year")
        st.info(f"🥗 Diet: {diet_emissions} tonnes CO2 per year")
        st.info(f"🗑️ Waste: {waste_emissions} tonnes CO2 per year")

    with col4:
        st.subheader("Total Carbon Footprint")

        st.info(f" 🌏 Your total carbon footprint is {total_emissions} tonnes CO2 per year")
        st.warning("India per capita CO2 emissions: 2.19 tonnes per person in 2025 (territorial CO2, Our World in Data).")

    #bar chart of emissions by category
    st.subheader("Where your emissions come from")
    categories = ["Transportation", "Electricity", "Diet", "Waste"]
    values = [transportation_emissions, electricity_emissions, diet_emissions, waste_emissions]
    chart_df = pd.DataFrame({"Tonnes CO2 per year": values}, index=categories)
    st.bar_chart(chart_df)

    #largest source
    if total_emissions > 0:
        biggest = categories[values.index(max(values))]
        share = max(values) / total_emissions * 100
        st.success(f"Your largest source is {biggest.lower()} ({share:.0f}% of your total).")

#sources for the emission factors
with st.expander("Emission factors and sources"):
    st.write(f"Transportation: {EMISSION_FACTORS[country]['Transportation']} kg CO2 per km. Source: petrol hatchback under 1400 cc with 8% real-world uplift, India GHG Program, India Specific Road Transport Emission Factors (2015).")
    st.write(f"Electricity: {EMISSION_FACTORS[country]['Electricity']} kg CO2 per kWh. Source: CEA CO2 Baseline Database for the Indian Power Sector, Version 22.0 (August 2026), all-India weighted average, FY2025-26.")
    st.write(f"Diet: {EMISSION_FACTORS[country]['Diet']} kg CO2 per meal. Source: derived from Green et al. (2018), Science of the Total Environment: 2.42 kg CO2e per person per day, divided by 3 meals.")
    st.write(f"Waste: {EMISSION_FACTORS[country]['Waste']} kg CO2 per kg. Source: US EPA Emission Factors Hub (2024), landfilled mixed waste, converted to per kg. Approximate, not India-specific.")