import streamlit as st
import requests
import pandas as pd
import plotly.express as px


# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="RenewOpt Dashboard",
    layout="wide",
)

st.title("⚡ RenewOpt Energy Optimization Dashboard")


# =====================================
# SIDEBAR INPUTS
# =====================================

st.sidebar.header("Simulation Parameters")

days = st.sidebar.slider(
    "Simulation Days",
    1,
    14,
    3
)

solar_capacity = st.sidebar.slider(
    "Solar Capacity (MW)",
    50,
    1000,
    250
)

wind_capacity = st.sidebar.slider(
    "Wind Capacity (MW)",
    50,
    1000,
    150
)

battery_capacity = st.sidebar.slider(
    "Battery Capacity (MWh)",
    50,
    2000,
    300
)

compute_capacity = st.sidebar.slider(
    "Compute Capacity (MW)",
    0,
    500,
    100
)


# =====================================
# RUN BUTTON
# =====================================

run_button = st.sidebar.button(
    "Run Optimization"
)


# =====================================
# API CALL
# =====================================

if run_button:

    payload = {

        "days": days,

        "solar_capacity_mw": solar_capacity,

        "wind_capacity_mw": wind_capacity,

        "battery_capacity_mwh": battery_capacity,

        "battery_charge_mw": 80,

        "battery_discharge_mw": 80,

        "compute_max_mw": compute_capacity,
    }

    response = requests.post(
        "http://127.0.0.1:8000/simulate",
        json=payload,
    )

    results = response.json()


    # =====================================
    # KPI METRICS
    # =====================================

    st.header("Optimization Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Compute Energy (MWh)",
        round(results["total_compute_energy"], 2)
    )

    col2.metric(
        "Grid Imports (MWh)",
        round(results["total_grid_import"], 2)
    )

    col3.metric(
        "Final Battery SOC",
        round(results["final_battery_soc"], 2)
    )

    col4.metric(
        "Average Price ($/MWh)",
        round(results["average_price"], 2)
    )


    # =====================================
    # TIMESERIES DATAFRAME
    # ========================

    df = pd.DataFrame(
        results["timeseries"]
    )

    # =====================================
    # RENEWABLE VS DEMAND
    # =====================================

    st.subheader(
        "Renewable Generation vs Demand"
    )

    fig1 = px.line(

        df,

        x="index",

        y=[
            "renewable",
            "demand",
        ],

        title="Renewable vs Demand",
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # =====================================
    # ELECTRICITY PRICE
    # =====================================

    st.subheader(
        "Dynamic Electricity Pricing"
    )

    fig2 = px.line(

        df,

        x="index",

        y="price",

        title="Electricity Price",
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # =====================================
    # COMPUTE LOAD
    # =====================================

    st.subheader(
        "Renewable-Aware Compute Scheduling"
    )

    fig3 = px.line(

        df,

        x="index",

        y="optimized_compute",

        title="Compute Load",
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # =====================================
    # BATTERY SOC
    # =====================================

    st.subheader(
        "Battery State of Charge"
    )

    fig4 = px.line(

        df,

        x="index",

        y="optimized_soc",

        title="Battery SOC",
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    # =====================================
    # BATTERY DISPATCH
    # =====================================

    st.subheader(
        "Battery Dispatch"
    )

    fig5 = px.line(

        df,

        x="index",

        y=[
            "optimized_charge",
            "optimized_discharge",
        ],

        title="Battery Charge / Discharge",
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

    # =====================================
    # GRID IMPORTS
    # =====================================

    st.subheader(
        "Grid Imports"
    )

    fig6 = px.line(

        df,

        x="index",

        y="optimized_grid_import",

        title="Grid Imports",
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )

    # =====================================
    # RAW DATA
    # =====================================

    st.subheader(
        "Optimization Timeseries Data"
    )

    st.dataframe(df)
