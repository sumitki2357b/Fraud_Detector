import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.write("App started...")

st.set_page_config(page_title="Financial Fraud Detector", layout="wide")

st.markdown("""
<style>
body {
    background-color: #e6f2ff;
}
</style>
""", unsafe_allow_html=True)

st.title("💳 Financial Fraud Detector")

tab1, tab2 = st.tabs(["Dashboard", "More Info"])

file = st.file_uploader("Upload CSV File")

if file:

    if st.button("Generate Fraud Report"):

        with st.spinner("Analyzing..."):

            try:
                res = requests.post(
                    ""https://fraud-detector-4j4o.onrender.com"",
                    files={"file": file}
                )

                data = res.json()

            except:
                st.error("Backend not running")
                st.stop()

        if "error" in data:
            st.error(data["error"])
            st.stop()

        # DASHBOARD
        with tab1:

            col1, col2, col3, col4, col5 = st.columns(5)

            col1.metric("Total Txn", data["total_transactions"])
            col2.metric("Fraud", data["fraud_detected"])
            col3.metric("Fraud Rate", round(data["fraud_rate"], 3))
            col4.metric("F1 Score", data["metrics"]["f1"])
            col5.metric("Recall", data["metrics"]["recall"])

            st.subheader("Fraud Distribution")

            pie_data = data["fraud_vs_normal"]

            fig, ax = plt.subplots()
            ax.pie(
                [pie_data["fraud"], pie_data["normal"]],
                labels=["Fraud", "Normal"],
                autopct="%1.1f%%"
            )
            st.pyplot(fig)

            st.subheader("Fraud by Hour")

            hour_df = pd.DataFrame(
                list(data["fraud_by_hour"].items()),
                columns=["hour", "fraud"]
            )

            hour_df = hour_df.sort_values("hour")

            st.line_chart(hour_df.set_index("hour"))

            st.subheader("Patterns Detected")
            st.write(data["pattern_count"])

        # MORE INFO
        with tab2:

            st.subheader("Insights")

            for ins in data["insights"]:
                st.write("•", ins)
