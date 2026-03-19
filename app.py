import streamlit as st
import streamlit.components.v1 as components
import json
import os
from PIL import Image

# Import the existing analytics functions from the project
from EDA import EDA
from cluster_map import generate_cluster_map

# Set the page configuration for the web app
st.set_page_config(
    page_title="Venue Sentiment & Popularity Analytics",
    page_icon="🌍",
    layout="wide"
)

# ---------------- LOAD CATEGORIES ----------------
@st.cache_data
def load_categories(file_path):
    """Loads Foursquare categories from JSON and caches them for performance."""
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    categories = {}
    for item in data['foursquare_venues']:
        main_category, main_id = list(item['main_category'].items())[0]
        sub_categories = item['sub_categories']

        categories[main_category] = {
            'id': main_id,
            'sub_categories': sub_categories
        }

    return categories

# Load categories from the JSON file
categories = load_categories('foursquare_venue_categories.json')

# ---------------- MAIN UI FRONTEND ----------------
st.title("Exploratory Data Analysis On Geolocational Data")
st.markdown("Analyze venue popularity, view spatial clustering, and perform NLP sentiment analysis on location data.")

# Create a clean sidebar for inputs
st.sidebar.header("Search Parameters")
place = st.sidebar.text_input("Enter Place Name:", value="")

main_category_var = st.sidebar.selectbox(
    "Select Main Category:",
    list(categories.keys())
)

# Dynamically load subcategories based on the main category selected
sub_category_var = st.sidebar.selectbox(
    "Select Sub Category:",
    list(categories[main_category_var]['sub_categories'].keys())
)

# Submission Button
if st.sidebar.button("Analyze", type="primary"):
    if not place.strip():
        st.sidebar.error("⚠️ Please enter a valid place name.")
    else:
        # Show a loading spinner while the backend processes data
        with st.spinner(f"Analyzing data for '{place}'... This might take a moment."):
            main_category_id = categories[main_category_var]['id']
            sub_category_id = categories[main_category_var]['sub_categories'][sub_category_var]

            try:
                # Generate maps and visuals from existing project logic
                eda_map, visuals = EDA(place=place, category_id=sub_category_id, category_name=sub_category_var)
                here_map = generate_cluster_map(place=place)

                if not eda_map or not here_map:
                    st.error("❌ Maps could not be generated. Please check your data source or API availability.")
                else:
                    # Save local map HTML files identically to main.py
                    eda_file = "foursquare_map.html"
                    cluster_file = "cluster_map.html"
                    eda_map.save(eda_file)
                    here_map.save(cluster_file)

                    st.success(f"✅ Analysis for **{place}** complete!")

                    # Display the interactive HTML Maps side-by-side
                    st.header("Interactive Maps")
                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("Foursquare Venue Analysis")
                        with open(eda_file, 'r', encoding='utf-8') as f:
                            components.html(f.read(), height=500, scrolling=True)

                    with col2:
                        st.subheader("Clustered Points of Interest")
                        with open(cluster_file, 'r', encoding='utf-8') as f:
                            components.html(f.read(), height=500, scrolling=True)

                    # Display NLP Visuals side-by-side if they were generated
                    if visuals:
                        st.divider()
                        st.header("NLP Sentiment & Keyword Analysis Results")
                        viz_col1, viz_col2 = st.columns(2)

                        if "graph" in visuals and os.path.exists(visuals["graph"]):
                            with viz_col1:
                                st.subheader("Sentiment Distribution")
                                st.image(Image.open(visuals["graph"]), use_container_width=True)

                        if "wordcloud" in visuals and os.path.exists(visuals["wordcloud"]):
                            with viz_col2:
                                st.subheader("Keyword Cloud")
                                st.image(Image.open(visuals["wordcloud"]), use_container_width=True)

            except Exception as e:
                st.error(f"🚨 Application Error: {str(e)}")
