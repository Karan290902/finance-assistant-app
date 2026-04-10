import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go

# Page setup
st.set_page_config(page_title="AI Finance Assistant", page_icon="💰", layout="wide")

# Load model
@st.cache_resource
def load_model():
    model = joblib.load('savings_model.pkl')
    features = joblib.load('feature_names.pkl')
    return model, features

model, feature_names = load_model()

# Header
st.title("💰 AI-Driven Personal Finance Assistant")
st.markdown("*A Behavioral FinTech Approach for College Students*")

# Sidebar inputs
st.sidebar.header("📝 Enter Your Details")

income = st.sidebar.number_input("Monthly Income (₹)", min_value=0, max_value=50000, value=15000)
expenses = st.sidebar.number_input("Monthly Expenses (₹)", min_value=0, max_value=50000, value=12000)

st.sidebar.markdown("---")
st.sidebar.subheader("🧠 Behavioral Factors (1-5)")

impulse = st.sidebar.slider("Impulse Spending", 1, 5, 3)
goal = st.sidebar.slider("Goal Orientation", 1, 5, 3)
peer = st.sidebar.slider("Peer Influence", 1, 5, 3)
emotional = st.sidebar.slider("Emotional Spending", 1, 5, 3)
literacy = st.sidebar.slider("Financial Literacy", 1, 5, 3)

# Predict button
if st.sidebar.button("🔮 Predict My Savings", type="primary"):
    # Make prediction
    input_data = np.array([[income, expenses, impulse, goal, peer, emotional, literacy]])
    predicted_rate = model.predict(input_data)[0]
    
    # Calculate current
    current_savings = max(0, income - expenses)
    current_rate = (current_savings / income * 100) if income > 0 else 0
    
    # Display results
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Current Monthly Savings", f"₹{current_savings:,.0f}")
    
    with col2:
        st.metric("Current Savings Rate", f"{current_rate:.1f}%")
    
    with col3:
        st.metric("AI Predicted Savings Rate", f"{predicted_rate:.1f}%", 
                  delta=f"{predicted_rate - current_rate:.1f}%")
    
    # Recommendation
    st.subheader("💡 AI Recommendation")
    
    if predicted_rate > current_rate:
        st.success(f"✨ You can save {predicted_rate - current_rate:.1f}% more! Here's how:")
        
        if impulse >= 4:
            st.write("• 🛑 **Control impulse spending** - Wait 24 hours before non-essential purchases")
        if goal <= 3:
            st.write("• 🎯 **Set specific savings goals** - Use the SMART framework")
        if peer >= 4:
            st.write("• 👥 **Manage peer influence** - Suggest budget-friendly activities")
        if emotional >= 4:
            st.write("• ❤️ **Reduce emotional spending** - Find free stress relievers")
        if literacy <= 3:
            st.write("• 📚 **Improve financial literacy** - Learn about budgeting and saving")
    else:
        st.success("🎉 Great job! Your saving habits are excellent. Keep it up!")

# Footer
st.markdown("---")
st.markdown("*FinX Institute | Master of Management Studies in Financial Technology*")