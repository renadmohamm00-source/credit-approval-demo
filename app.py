import streamlit as st

st.set_page_config(page_title="ANN Credit Demo", page_icon="🤖")

st.title("Credit Approval Prediction")
st.subheader("Artificial Neural Network - ANN202")

st.info("Educational demonstration using a sample from our project dataset.")

st.write("### Sample Prediction")

st.write("Sample probability: **85.47%**")
st.success("Sample Prediction: Approved (+)")

st.caption("This is an educational example, not a real credit decision.")
