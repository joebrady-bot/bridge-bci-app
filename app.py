import streamlit as st

from datetime import date

from elements import *

from database import *

from bci_calculator import *

from pdf_export import *

create_database()

st.set_page_config(
    page_title="BCI Bridge Inspection",
    layout="wide"
)

st.title("Bridge Inspection App")

tab1, tab2, tab3 = st.tabs([
    "Inspection",
    "Dashboard",
    "Export"
])

with tab1:

    st.header("Bridge Details")

    bridge_name = st.text_input(
        "Bridge Name"
    )

    bridge_ref = st.text_input(
        "Bridge Reference"
    )

    inspector = st.text_input(
        "Inspector"
    )

    inspection_date = st.date_input(
        "Inspection Date",
        date.today()
    )

    st.divider()

    st.header("Element Inspection")

    element = st.selectbox(
        "Element",
        ELEMENTS
    )

    defect = st.selectbox(
        "Defect Type",
        DEFECT_TYPES
    )

    severity = st.slider(
        "Severity",
        1,
        5,
        1
    )

    extent = st.selectbox(
        "Extent",
        EXTENT
    )

    priority = st.selectbox(
        "Priority",
        PRIORITY
    )

    notes = st.text_area(
        "Notes"
    )

    photo = st.file_uploader(
        "Upload Photo",
        type=["jpg","jpeg","png"]
    )

    photo_path = ""

    if photo:

        photo_path = f"photos/{photo.name}"

        with open(photo_path,"wb") as f:
            f.write(photo.read())

        st.image(photo)

    if st.button("Save Defect"):

        save_record(

            (
                bridge_name,
                bridge_ref,
                inspector,
                str(inspection_date),
                element,
                defect,
                severity,
                extent,
                notes,
                photo_path,
                priority
            )

        )

        st.success("Saved")

with tab2:

    st.header("Inspection Dashboard")

    import sqlite3
    import pandas as pd

    conn = sqlite3.connect(
        "bridge_inspections.db"
    )

    df = pd.read_sql(
        "SELECT * FROM inspections",
        conn
    )

    st.metric(
        "Total Defects",
        len(df)
    )

    if len(df) > 0:

        avg_bci = calculate_bci(
            df["severity"].tolist()
        )

        crit_bci = calculate_critical(
            df["severity"].tolist()
        )

        st.metric(
            "BCI Average",
            avg_bci
        )

        st.metric(
            "BCI Critical",
            crit_bci
        )

        st.dataframe(
            df,
            use_container_width=True
        )

with tab3:

    st.header("Export Report")

    if st.button("Generate PDF"):

        report_data = {

            "Bridge Name": bridge_name,
            "Bridge Ref": bridge_ref,
            "Inspector": inspector,
            "Date": inspection_date

        }

        filename = (
            f"reports/"
            f"{bridge_ref}_report.pdf"
        )

        generate_pdf(
            report_data,
            filename
        )

        with open(
            filename,
            "rb"
        ) as file:

            st.download_button(

                "Download PDF",

                file,

                file_name=
                f"{bridge_ref}_report.pdf"

            )