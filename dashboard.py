"""Explore the committed IDR metadata snapshot through SQLite."""
from pathlib import Path
import sqlite3

import altair as alt
import pandas as pd
import streamlit as st

DB_PATH = Path(__file__).resolve().with_name("microscopy.db")

st.set_page_config(page_title="Microscopy Resource Explorer", layout="wide")
st.title("Microscopy Resource Explorer")
st.write(
    "Explore Image Data Resource (IDR) dataset metadata. Choose a time-point "
    "category below to update all three charts and the metadata table."
)
st.caption(
    "These are dataset-level descriptions, not biological measurements. "
    "Dimensions are reported averages and storage sizes may be rounded. "
    "The time-point filter groups records by reported T dimension; "
    "it does not analyze changes over time."
)

try:
    # Read-only mode prevents a missing database from becoming an empty file.
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        data = pd.read_sql_query("SELECT * FROM microscopy_datasets", conn)
except (sqlite3.Error, pd.errors.DatabaseError):
    st.error(
        "The microscopy database is missing or unreadable. From the project "
        "folder, run python clean_data.py followed by python database.py, "
        "then refresh this page."
    )
    st.stop()

required = {"study_id", "image_count", "size_tb", "dimension_t"}
if not required.issubset(data.columns):
    st.error("The database schema is incomplete. Rebuild it with python database.py.")
    st.stop()

category = st.selectbox(
    "Reported time points",
    ["All datasets", "Single time point (T = 1)", "Multiple time points (T > 1)"],
    help="T is the reported average time dimension in the source metadata.",
)
filtered = data
if category == "Single time point (T = 1)":
    filtered = data[data["dimension_t"] == 1]
elif category == "Multiple time points (T > 1)":
    filtered = data[data["dimension_t"] > 1]

st.metric("Matching dataset records", len(filtered))
if filtered.empty:
    st.info("No dataset records match this selection. Choose another category.")
    st.stop()

st.subheader("Largest datasets by reported storage")
storage = filtered.nlargest(10, "size_tb")
st.altair_chart(
    alt.Chart(storage).mark_bar().encode(
        x=alt.X("size_tb:Q", title="Reported storage (TB)"),
        y=alt.Y("study_id:N", sort="-x", title="Dataset identifier"),
        tooltip=["study_id", "size_tb", "image_count"],
    ).properties(height=300),
    use_container_width=True,
)

st.subheader("Datasets with the most reported images")
images = filtered.nlargest(10, "image_count")
st.altair_chart(
    alt.Chart(images).mark_bar().encode(
        x=alt.X("image_count:Q", title="Reported image count"),
        y=alt.Y("study_id:N", sort="-x", title="Dataset identifier"),
        tooltip=["study_id", "image_count", "size_tb"],
    ).properties(height=300),
    use_container_width=True,
)

st.subheader("Reported image count and storage")
st.altair_chart(
    alt.Chart(filtered).mark_circle(size=65, opacity=0.65).encode(
        x=alt.X("image_count:Q", title="Reported image count"),
        y=alt.Y("size_tb:Q", title="Reported storage (TB)"),
        tooltip=["study_id", "image_count", "size_tb", "dimension_t"],
    ).properties(height=300),
    use_container_width=True,
)
st.caption("Hover over a chart mark for metadata. Counts and sizes describe dataset resources.")
st.subheader("Matching dataset metadata")
st.dataframe(filtered, hide_index=True, use_container_width=True)
