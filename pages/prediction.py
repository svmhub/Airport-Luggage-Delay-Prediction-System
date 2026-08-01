# ========================================
# Import Section
# ========================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib

from utils.helper import feature_engineering

# ========================================
# Load Model
# ========================================

@st.cache_resource
def load_model():
    return joblib.load("/home/acdsd10/Desktop/GA/models/pipeline.pkl")

model = load_model()

# ========================================
# Main Function
# ========================================

def app():

    st.title("🔮 Airport Luggage Delay Prediction")

    st.markdown("---")

    domain = st.selectbox("Airport Domain", ["Airport"])

    unit_id = st.number_input("Unit ID", value=1)

    cycle = st.number_input("Cycle", value=100)

    counter = st.number_input("Counter", value=1)

    bag_type = st.selectbox("Bag Type", ["Cabin", "Medium", "Large"])

    # peak_period = st.selectbox("Peak Period", ["Yes", "No"])

    peak_period = st.selectbox("Peak Period", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

    presence_confidence = st.slider("Presence Confidence", 0.0, 1.0, 0.95)

    power_kw = st.number_input("Power (kW)", value=5.0)

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🧳 Bag Information")

        bag_weight_kg = st.number_input(
            "Bag Weight (kg)",
            min_value=0.1,
            value=15.0,
            step=0.5
        )

        bag_length_mm = st.number_input(
            "Bag Length (mm)",
            value=650
        )

        bag_width_mm = st.number_input(
            "Bag Width (mm)",
            value=450
        )

        bag_height_mm = st.number_input(
            "Bag Height (mm)",
            value=250
        )

        bag_rigidity_factor = st.slider(
            "Bag Rigidity",
            0.0,
            1.0,
            0.6
        )

    with col2:

        st.subheader("⚙️ Conveyor Information")

        throughput_bph = st.number_input(
            "Throughput (bags/hour)",
            value=500
        )

        belt_speed_mps = st.number_input(
            "Belt Speed (m/s)",
            value=1.5
        )

        gap_to_prev_bag_mm = st.number_input(
            "Gap to Previous Bag (mm)",
            value=500
        )

        inter_arrival_s = st.number_input(
            "Inter-arrival Time (s)",
            value=5.0
        )

        load_cell_kg = st.number_input(
            "Load Cell (kg)",
            value=20.0
        )

    st.subheader("⚡ Motor Information")

    col3, col4 = st.columns(2)

    with col3:

        motor_temp_C = st.number_input(
            "Motor Temperature (°C)",
            value=45.0
        )

        common_belt_current_A = st.number_input(
            "Common Belt Current (A)",
            value=12.0
        )

    with col4:

        counter_belt_current_A = st.number_input(
            "Counter Belt Current (A)",
            value=11.5
        )

        vibration_rms_g = st.number_input(
            "Vibration RMS (g)",
            value=0.35
        )

    st.subheader("🌡️ Environment")

    col5, col6 = st.columns(2)

    with col5:

        ambient_temp_C = st.number_input(
            "Ambient Temperature (°C)",
            value=30.0
        )

    with col6:

        ambient_humidity_pct = st.slider(
            "Humidity (%)",
            0,
            100,
            60
        )

    st.subheader("📅 Time")

    timestamp = st.datetime_input(
        "Timestamp"
    )

    st.subheader("🛠️ System Health")

    col7, col8 = st.columns(2)

    with col7:

        health_index = st.slider(
            "Health Index",
            0.0,
            1.0,
            0.95
        )

        RUL_cycles = st.number_input(
            "Remaining Useful Life (Cycles)",
            min_value=0,
            value=1000
        )

        fault_progress = st.slider(
            "Fault Progress",
            0.0,
            1.0,
            0.0
        )

        fault_active = st.selectbox(
            "Fault Active",
            [0, 1]
        )

    with col8:

        fault_type = st.selectbox(

            "Fault Type",

            [

                "None",

                "Motor",

                "Bearing",

                "Sensor",

                "Belt"

            ]

        )

        jam_event = st.selectbox(

            "Jam Event",

            [0, 1]

        )

        event_failure = st.selectbox(

            "Event Failure",

            [0, 1]

        )

        is_censored = st.selectbox(

            "Is Censored",

            [0, 1]

        )


    if st.button("🚀 Predict Delay", use_container_width=True):

        # Prediction code will be added next.
        st.success("Inputs captured successfully.")

    input_data = {

        "domain": domain,

        "unit_id": unit_id,

        "cycle": cycle,

        "counter": counter,

        "bag_type": bag_type,

        "peak_period": peak_period,

        "presence_confidence": presence_confidence,

        "power_kw": power_kw,

        "bag_weight_kg": bag_weight_kg,

        "bag_length_mm": bag_length_mm,

        "bag_width_mm": bag_width_mm,

        "bag_height_mm": bag_height_mm,

        "bag_rigidity_factor": bag_rigidity_factor,

        "throughput_bph": throughput_bph,

        "belt_speed_mps": belt_speed_mps,

        "gap_to_prev_bag_mm": gap_to_prev_bag_mm,

        "inter_arrival_s": inter_arrival_s,

        "load_cell_kg": load_cell_kg,

        "motor_temp_C": motor_temp_C,

        "common_belt_current_A": common_belt_current_A,

        "counter_belt_current_A": counter_belt_current_A,

        "vibration_rms_g": vibration_rms_g,

        "ambient_temp_C": ambient_temp_C,

        "ambient_humidity_pct": ambient_humidity_pct,

        "timestamp": timestamp,

        "fault_type": fault_type,

        "jam_event": jam_event,

        "event_failure": event_failure,

        "is_censored": is_censored,

        "health_index": health_index,

        "fault_progress": fault_progress,

        "fault_active": fault_active,

        "RUL_cycles": RUL_cycles

    }

    df = pd.DataFrame([input_data])

    # Numeric columns
    numeric_columns = [
        "cycle",
        "bag_weight_kg",
        "bag_length_mm",
        "bag_width_mm",
        "bag_height_mm",
        "bag_rigidity_factor",
        "peak_period",
        "inter_arrival_s",
        "ambient_temp_C",
        "ambient_humidity_pct",
        "belt_speed_mps",
        "counter_belt_current_A",
        "common_belt_current_A",
        "load_cell_kg",
        "presence_confidence",
        "vibration_rms_g",
        "motor_temp_C",
        "gap_to_prev_bag_mm",
        "power_kw",
        "throughput_bph",
        "health_index",
        "fault_progress",
        "fault_active",
        "jam_event",
        "RUL_cycles",
        "event_failure",
        "is_censored",
        "Year",
        "Month",
        "Day",
        "Hour",
        "Minute",
        "bag_volume_mm3",
        "bag_volume_litre",
        "bag_density",
        "length_width_ratio",
        "height_width_ratio",
        "belt_load_ratio",
        "current_difference",
        "current_ratio",
        "temp_difference",
        "conveyor_load",
        "peak_hour",
        "large_bag",
        "heavy_bag",
        "soft_bag",
        "belt_stress_score",
        "mechanical_stress",
        "environmental_stress"
    ]

    categorical_columns = [
        "domain",
        "unit_id",
        "counter",
        "bag_type",
        "fault_type",
        "Weekday",
        "bag_spacing",
        "traffic"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    for col in categorical_columns:
        if col in df.columns:
            df[col] = df[col].astype(str)

    df = feature_engineering(df)

    expected_columns = model.named_steps["preprocessor"].feature_names_in_

    df = df[expected_columns]

    missing = set(expected_columns) - set(df.columns)
    
    st.write("Missing Features(if any):")

    # st.write(sorted(missing))

    # st.write(df.dtypes)

    # st.dataframe(df.T)

    prediction = model.predict(df)[0]

    st.markdown("---")

    st.subheader("🎯 Prediction Result")

    #st.metric("Predicted Delay", f"{prediction:.3f} seconds")

    if prediction < 0.20:
        # st.success("🟢 Normal Operation")
        status = "🟢 Normal Delay"
        color = "green"

    elif prediction < 0.50:
        # st.warning("🟡 Moderate Delay")
        status = "🟡 Moderate Delay"
        color = "orange"

    else:
        # st.error("🔴 High Delay")
        status = "🔴 High Delay"
        color = "red"

    st.markdown(
        f"""
    <div style="
        background-color:#f8f9fa;
        padding:25px;
        border-radius:15px;
        border-left:8px solid {color};
        box-shadow:0px 2px 8px rgba(0,0,0,0.2);
    ">

    <h2>⏱ Predicted Delay</h2>

    <h1 style="color:{color};">
    {prediction:.3f} seconds
    </h1>

    <h3>{status}</h3>

    </div>
    """,
        unsafe_allow_html=True
    )

    st.markdown("### 📋 Interpretation")

    if prediction < 0.20:

        st.success("The baggage handling system is operating normally with negligible delay.")

    elif prediction < 0.50:

        st.warning("Moderate delay detected. Conveyor load and throughput should be monitored.")

    else:

        st.error("High delay predicted. Immediate inspection of conveyor, motor, and traffic conditions is recommended.")

    st.markdown("---")

    st.subheader("📊 Input Summary")

    summary = pd.DataFrame({

        "Feature":[

            "Bag Weight",

            "Throughput",

            "Belt Speed",

            "Motor Temperature",

            "Humidity",

            "Traffic",

            "Bag Spacing"

        ],

        "Value":[

            bag_weight_kg,

            throughput_bph,

            belt_speed_mps,

            motor_temp_C,

            ambient_humidity_pct,

            df["traffic"].iloc[0],

            df["bag_spacing"].iloc[0]

        ]

    })

    st.dataframe(summary, use_container_width=True, hide_index=True)

    with st.expander("🔍 Engineered Features"):
        st.dataframe(df)

    st.markdown("---")

    st.info(
        """
        **Model Information**

        • Algorithm : Random Forest Regressor

        • R² Score : 0.990

        • Cross Validation R² : 0.989

        • Features Used : 57

        • Prediction Type : Regression
        """
    )