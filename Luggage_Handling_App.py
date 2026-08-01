# =====================================
# Import Section
# =====================================

import streamlit as st

from utils.constants import *

from streamlit_option_menu import option_menu

from pages import (
    home,
    prediction,
    performance,
    feature_importance,
    dataset,
    about
)

# =====================================
# Page Setup
# =====================================

st.set_page_config(

    page_title="Airport Luggage Delay Prediction",

    page_icon="🛄",

    layout="wide"
)

selected = option_menu(

    menu_title=None,

    options=[
        "Home",
        "Prediction",
        "Performance",
        "Features",
        "Dataset",
        "About"
    ],

    icons=[
        "house",
        "magic",
        "graph-up",
        "bar-chart",
        "database",
        "info-circle"
    ],

    orientation="horizontal",

    default_index=0
)

if selected == "Home":

    home.app()

elif selected == "Prediction":

    prediction.app()

elif selected == "Performance":

    performance.app()

elif selected == "Features":

    feature_importance.app()

elif selected == "Dataset":

    dataset.app()

elif selected == "About":

    about.app()