# ========================================
# Import Section
# ========================================

import pandas as pd
import numpy as np

# ========================================
# Feature Engineering Function
# ========================================

def feature_engineering(df):

    df = df.copy()

    # -----------------------------
    # Bag Features
    # -----------------------------

    df["bag_volume_mm3"] = (
        df["bag_length_mm"]
        * df["bag_width_mm"]
        * df["bag_height_mm"]
    )

    df["bag_volume_litre"] = (
        df["bag_volume_mm3"] / 1_000_000
    )

    df["bag_density"] = (
        df["bag_weight_kg"]
        / (df["bag_volume_litre"] + 1e-6)
    )

    df["length_width_ratio"] = (
        df["bag_length_mm"]
        / (df["bag_width_mm"] + 1)
    )

    df["height_width_ratio"] = (
        df["bag_height_mm"]
        / (df["bag_width_mm"] + 1)
    )

    # -----------------------------
    # Conveyor Features
    # -----------------------------

    df["belt_load_ratio"] = (
        df["throughput_bph"]
        /
        (df["belt_speed_mps"] + 0.1)
    )

    df["current_difference"] = (
        df["common_belt_current_A"]
        -
        df["counter_belt_current_A"]
    )

    df["current_ratio"] = (
        df["common_belt_current_A"]
        /
        (df["counter_belt_current_A"] + 0.1)
    )

    df["temp_difference"] = (
        df["motor_temp_C"]
        -
        df["ambient_temp_C"]
    )

    df["conveyor_load"] = (
        df["load_cell_kg"]
        *
        df["throughput_bph"]
    )

    # -----------------------------
    # Stress Features
    # -----------------------------

    df["belt_stress_score"] = (
        df["belt_speed_mps"]
        *
        df["load_cell_kg"]
    )

    df["mechanical_stress"] = (
        df["vibration_rms_g"]
        *
        df["load_cell_kg"]
    )

    df["environmental_stress"] = (
        df["ambient_temp_C"]
        *
        df["ambient_humidity_pct"]
    )

    # -----------------------------
    # Time Features
    # -----------------------------

    df["Year"] = pd.to_datetime(df["timestamp"]).dt.year

    df["Month"] = pd.to_datetime(df["timestamp"]).dt.month

    df["Day"] = pd.to_datetime(df["timestamp"]).dt.day

    df["Hour"] = pd.to_datetime(df["timestamp"]).dt.hour

    df["Minute"] = pd.to_datetime(df["timestamp"]).dt.minute

    weekday_map = {
        0: "Monday",
        1: "Tuesday",
        2: "Wednesday",
        3: "Thursday",
        4: "Friday",
        5: "Saturday",
        6: "Sunday"
        }

    df["Weekday"] = (pd.to_datetime(df["timestamp"]).dt.dayofweek.map(weekday_map))

    #df["Weekday"] = pd.to_datetime(df["timestamp"]).dt.dayofweek

    # -----------------------------
    # Peak Hour
    # -----------------------------

    df["peak_hour"] = np.where(
        df["Hour"].between(7, 10)
        |
        df["Hour"].between(17, 20),
        1,
        0,
    )

    # -----------------------------
    # Binary Features
    # -----------------------------

    df["large_bag"] = np.where(
        df["bag_volume_litre"] > 100,
        1,
        0,
    )

    df["heavy_bag"] = np.where(
        df["bag_weight_kg"] > 25,
        1,
        0,
    )

    df["soft_bag"] = np.where(
        df["bag_rigidity_factor"] < 0.5,
        1,
        0,
    )

    # -----------------------------
    # Categorical Features
    # -----------------------------

    df["bag_spacing"] = np.where(
        df["gap_to_prev_bag_mm"] < 300,
        "Close",
        "Far",
    )

    df["traffic"] = np.where(
        df["throughput_bph"] > 500,
        "High",
        "Normal",
    )

    # -----------------------------
    # Drop Timestamp
    # -----------------------------

    df.drop(
        columns=["timestamp"],
        inplace=True,
        errors="ignore",
    )

    return df
