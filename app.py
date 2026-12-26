import streamlit as st
import pandas as pd
import plotly.express as px

from file_analyzer import analyze_files


st.set_page_config(
    page_title="File Storage Intelligence",
    page_icon="📁",
    layout="wide"
)


st.title("📁 File Duplicate Finder & Storage Intelligence")

st.caption(
    "Analyze uploaded files, detect exact duplicates "
    "and understand storage usage."
)


st.sidebar.header("Upload Files")

uploaded_files = st.sidebar.file_uploader(
    "Choose files to analyze",
    accept_multiple_files=True,
    help="Upload multiple files for duplicate detection."
)


if not uploaded_files:
    st.info("Upload files from the sidebar to begin analysis.")

    st.markdown("""
    ### What this dashboard does

    - Identifies exact duplicate files using SHA-256.
    - Analyzes file categories and storage consumption.
    - Extracts image dimensions and formats.
    - Estimates potential storage savings.
    """)

    st.stop()


# Analyze uploaded files
try:
    df, storage_savings, duplicate_groups = analyze_files(
        uploaded_files
    )

except Exception as error:
    st.error(f"File analysis failed: {error}")
    st.stop()


if df.empty:
    st.warning("No valid non-empty files were uploaded.")
    st.stop()


# Overview
st.header("Storage Overview")

total_files = len(df)
total_size = df["Size (Bytes)"].sum()
duplicate_files = int(df["Duplicate"].sum())
unique_files = total_files - duplicate_files

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Files", total_files)

c2.metric(
    "Total Storage",
    f"{total_size / (1024 ** 2):.2f} MB"
)

c3.metric("Duplicate Files", duplicate_files)

c4.metric(
    "Potential Savings",
    f"{storage_savings / (1024 ** 2):.2f} MB"
)


st.divider()


# Duplicate analysis
st.header("Duplicate File Analysis")

if duplicate_files:

    st.warning(
        f"Found {duplicate_groups} duplicate groups "
        f"containing {duplicate_files} files."
    )

    duplicate_df = df[df["Duplicate"]].copy()

    st.dataframe(
        duplicate_df[
            [
                "File Name",
                "File Type",
                "Size (KB)",
                "SHA-256"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:

    st.success("No exact duplicate files detected.")


st.divider()


# File type analysis
st.header("File Type Distribution")

type_summary = (
    df.groupby("File Type", as_index=False)
    .agg(
        File_Count=("File Name", "count"),
        Total_Size_Bytes=("Size (Bytes)", "sum")
    )
)

col1, col2 = st.columns(2)

with col1:

    fig = px.pie(
        type_summary,
        names="File Type",
        values="File_Count",
        hole=0.4,
        title="Files by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.bar(
        type_summary,
        x="File Type",
        y="Total_Size_Bytes",
        title="Storage by Category"
    )

    st.plotly_chart(fig, use_container_width=True)


st.divider()


# Largest files
st.header("Largest Files")

largest_files = df.nlargest(
    min(10, len(df)),
    "Size (Bytes)"
)

fig = px.bar(
    largest_files,
    x="File Name",
    y="Size (KB)",
    title="Top 10 Largest Files"
)

st.plotly_chart(fig, use_container_width=True)


st.divider()


# Image metadata
st.header("Image Metadata")

image_df = df[
    df["Image Width"].notna()
].copy()

if not image_df.empty:

    st.dataframe(
        image_df[
            [
                "File Name",
                "Image Width",
                "Image Height",
                "Image Format",
                "Size (KB)"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No valid images found in the uploaded files.")


st.divider()


# Full report
st.header("Complete File Analysis")

st.dataframe(
    df.drop(columns=["SHA-256"]),
    use_container_width=True,
    hide_index=True
)


st.download_button(
    label="Download Analysis Report",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="file_analysis_report.csv",
    mime="text/csv"
)


st.success(
    f"Analysis completed: {unique_files} unique files "
    f"and {duplicate_files} duplicate files."
)

st.caption(
    "Storage savings represent the total size of extra "
    "copies beyond one retained copy per duplicate group. "
    "No uploaded files are deleted."
)