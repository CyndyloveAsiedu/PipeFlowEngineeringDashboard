# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 19:30:37 2026

@author: TRIPLE D.TECH
"""
"""
AI Documentation

AI Tool Used:
- ChatGPT (OpenAI) was used as an AI coding assistant.

Key Prompts Used:
1. "Help me build a Streamlit fluid flow engineering calculator."
2. "Add Reynolds number, velocity calculation, and Darcy-Weisbach pressure drop."
3. "Add a Pandas results table, Matplotlib graph, CSV download, and error handling."

Manual Fixes and Verification:
- Verified the engineering equations used for fluid flow calculations.
- Tested the Streamlit application outputs with different input values.
- Corrected code indentation and input validation issues during development.
- Verified that the results table, graph, and CSV download update correctly.
"""
import streamlit as st

st.title("PipeFlow Engineering Dashboard")
st.write(
    """
    This application analyses fluid flow behaviour in pipes by calculating
    velocity, Reynolds number, flow regime, and pressure losses using the
    Darcy-Weisbach equation.
    """
)

st.subheader("Interactive Fluid Flow Calculator")

st.write("""
### User Instructions
1. Enter the pipe and fluid properties using the sidebar.
2. The dashboard will calculate important flow parameters.
3. Results and graphs will update automatically.
""")

# ---------------- Sidebar ----------------

st.sidebar.header("Input Parameters")

density = st.sidebar.number_input(
    "Fluid Density (kg/m³)",
    min_value=1.0,
    value=1000.0
)

viscosity = st.sidebar.number_input(
    "Dynamic Viscosity (Pa·s)",
    min_value=0.000001,
    value=0.001
)

diameter = st.sidebar.number_input(
    "Pipe Diameter (m)",
    min_value=0.001,
    value=0.05
)

flow_rate = st.sidebar.number_input(
    "Flow Rate (m³/s)",
    min_value=0.00001,
    value=0.002
)

pipe_length = st.sidebar.number_input(
    "Pipe Length (m)",
    min_value=1.0,
    value=50.0
)

fluid = st.sidebar.selectbox(
    "Fluid Type",
    ["Water", "Oil", "Gas"]
)
# ---------------- Calculations ----------------

import math
# ---------------- Error Handling ----------------

if viscosity <= 0:
    st.error("Viscosity must be greater than zero.")

elif diameter <= 0:
    st.error("Pipe diameter must be greater than zero.")

elif flow_rate <= 0:
    st.error("Flow rate must be greater than zero.")

else:

    # Pipe cross-sectional area
    area = math.pi * (diameter / 2)**2

    # Pipe cross-sectional area
    area = math.pi * (diameter / 2)**2


    # Flow velocity
    velocity = flow_rate / area


    # Reynolds Number
    Re = (density * velocity * diameter) / viscosity


# Determine flow regime
if Re < 2300:
    flow_regime = "Laminar Flow"
elif Re >= 4000:
    flow_regime = "Turbulent Flow"
else:
    flow_regime = "Transitional Flow"


# Friction factor estimation
if Re < 2300:
    friction_factor = 64 / Re
else:
    friction_factor = 0.3164 / (Re ** 0.25)


# Darcy-Weisbach pressure loss
pressure_drop = (
    friction_factor
    * (pipe_length / diameter)
    * (density * velocity**2 / 2)
)


# ---------------- Display Results ----------------

st.subheader("Flow Results")

col1, col2 = st.columns(2)

with col1:
    st.metric("Flow Velocity (m/s)", round(velocity, 3))
    st.metric("Reynolds Number", round(Re, 2))

with col2:
    st.metric("Flow Regime", flow_regime)
    st.metric("Pressure Drop (Pa)", round(pressure_drop, 2))
    # ---------------- Results Table ----------------

import pandas as pd

results = pd.DataFrame({
    "Parameter": [
        "Fluid Density (kg/m³)",
        "Pipe Diameter (m)",
        "Flow Rate (m³/s)",
        "Velocity (m/s)",
        "Reynolds Number",
        "Pressure Drop (Pa)"
    ],
    "Value": [
        density,
        diameter,
        flow_rate,
        round(velocity, 3),
        round(Re, 2),
        round(pressure_drop, 2)
    ]
})

st.subheader("Calculation Summary")

st.dataframe(results)
# ---------------- Download Results ----------------

csv = results.to_csv(index=False)

st.download_button(
    label="Download Results as CSV",
    data=csv,
    file_name="PipeFlow_Results.csv",
    mime="text/csv"
)
# ---------------- Graph ----------------

import matplotlib.pyplot as plt

st.subheader("Pressure Drop vs Flow Rate")

flow_rates = [0.0005, 0.001, 0.0015, 0.002, 0.0025, 0.003]

pressure_drops = []

for q in flow_rates:
    velocity_graph = q / area
    
    Re_graph = (density * velocity_graph * diameter) / viscosity
    
    if Re_graph < 2300:
        f_graph = 64 / Re_graph
    else:
        f_graph = 0.3164 / (Re_graph ** 0.25)
    
    dp = (
        f_graph
        * (pipe_length / diameter)
        * (density * velocity_graph**2 / 2)
    )
    
    pressure_drops.append(dp)


fig, ax = plt.subplots()

ax.plot(flow_rates, pressure_drops, marker="o")

ax.set_xlabel("Flow Rate (m³/s)")
ax.set_ylabel("Pressure Drop (Pa)")
ax.set_title("Pipe Pressure Loss Behaviour")

st.pyplot(fig)
# ---------------- About Section ----------------

st.sidebar.markdown("---")

st.sidebar.info(
    """
    PipeFlow Engineering Dashboard

    Developed for Fluid Flow Analysis.

    Features:
    - Velocity calculation
    - Reynolds number analysis
    - Flow classification
    - Darcy-Weisbach pressure loss
    - Pressure drop visualization
    """
)

st.markdown("---")

st.caption(
    "PipeFlow Engineering Dashboard | Fluid Mechanics Application"
)
