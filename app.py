import streamlit as st

st.set_page_config(page_title="ANN Credit Demo", page_icon="💳")

st.title("Credit Approval Prediction")
st.subheader("Artificial Neural Network - ANN202")

st.info("Educational demonstration of a credit prediction interface.")

st.markdown("### Enter Sample Information")

credit_amount = st.number_input("Credit Amount", min_value=0, value=1000)
duration = st.number_input("Duration (months)", min_value=1, value=12)
age = st.number_input("Age", min_value=18, max_value=100, value=30)
income = st.number_input("Monthly Income", min_value=0, value=3000)

if st.button("Predict"):
    st.warning(
        "This interface is a demonstration prototype. "
        "It is not connected to the trained ANN model."
    )

    st.write("Entered sample information:")
    st.write("Credit Amount:", credit_amount)
    st.write("Duration:", duration)
    st.write("Age:", age)
    st.write("Monthly Income:", income)

    st.info(
        "To display a real ANN prediction, "
        "the trained model and preprocessing files must be connected."
    )

st.caption("ANN202 Academic Project - Educational Use Only")
