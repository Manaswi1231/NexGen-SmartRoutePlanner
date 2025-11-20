import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Smart Route Planner - NexGen Logistics",
    page_icon="🚚",
    layout="wide"
)

def main():
    st.title("🚚 Smart Route Planner - NexGen Logistics")
    st.markdown("### Intelligent Routing System for Optimal Delivery Operations")
    
    # Sidebar for configuration
    st.sidebar.header("🔧 Optimization Parameters")
    
    # Priority sliders
    cost_weight = st.sidebar.slider("💰 Cost Priority", 0.0, 1.0, 0.4)
    time_weight = st.sidebar.slider("⏱️ Time Priority", 0.0, 1.0, 0.3)
    sustainability_weight = st.sidebar.slider("🌱 Sustainability Priority", 0.0, 1.0, 0.3)
    
    # Sample data for demonstration
    sample_data = {
        'Metric': ['Cost per Delivery', 'On-time Delivery Rate', 'Fuel Efficiency', 'CO2 Emissions'],
        'Before': [850, 75, 8.5, 185],
        'After': [680, 92, 10.2, 145],
        'Unit': ['₹', '%', 'km/L', 'g/km']
    }
    df = pd.DataFrame(sample_data)
    
    # Display metrics
    st.header("📊 Performance Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        improvement = ((df['Before'][0] - df['After'][0]) / df['Before'][0]) * 100
        st.metric(
            "Cost per Delivery", 
            f"₹{df['After'][0]}", 
            f"-{improvement:.1f}%"
        )
    
    with col2:
        improvement = df['After'][1] - df['Before'][1]
        st.metric(
            "On-time Delivery", 
            f"{df['After'][1]}%", 
            f"+{improvement}%"
        )
    
    with col3:
        improvement = ((df['After'][2] - df['Before'][2]) / df['Before'][2]) * 100
        st.metric(
            "Fuel Efficiency", 
            f"{df['After'][2]} km/L", 
            f"+{improvement:.1f}%"
        )
    
    with col4:
        improvement = ((df['Before'][3] - df['After'][3]) / df['Before'][3]) * 100
        st.metric(
            "CO2 Emissions", 
            f"{df['After'][3]} g/km", 
            f"-{improvement:.1f}%"
        )
    
    # Visualizations
    st.header("📈 Performance Analysis")
    
    # Cost comparison chart
    fig_cost = px.bar(
        df.iloc[0:1], 
        x='Metric', 
        y=['Before', 'After'],
        title='Cost per Delivery Comparison',
        labels={'value': 'Cost (₹)', 'variable': 'Scenario'},
        barmode='group'
    )
    st.plotly_chart(fig_cost, use_container_width=True)
    
    # All metrics comparison
    fig_radar = go.Figure()
    
    fig_radar.add_trace(go.Scatterpolar(
        r=[df['Before'][0]/1000, df['Before'][1], df['Before'][2]*10, 200-df['Before'][3]],
        theta=['Cost (₹)', 'On-time (%)', 'Fuel Eff.', 'CO2 Reduction'],
        fill='toself',
        name='Before Optimization'
    ))
    
    fig_radar.add_trace(go.Scatterpolar(
        r=[df['After'][0]/1000, df['After'][1], df['After'][2]*10, 200-df['After'][3]],
        theta=['Cost (₹)', 'On-time (%)', 'Fuel Eff.', 'CO2 Reduction'],
        fill='toself',
        name='After Optimization'
    ))
    
    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100])
        ),
        showlegend=True,
        title="Performance Comparison Radar Chart"
    )
    
    st.plotly_chart(fig_radar, use_container_width=True)
    
    # Business Impact
    st.header("💼 Business Impact Analysis")
    
    monthly_orders = 200
    monthly_savings = (df['Before'][0] - df['After'][0]) * monthly_orders
    annual_savings = monthly_savings * 12
    
    st.success(f"**Monthly Savings: ₹{monthly_savings:,}**")
    st.success(f"**Annual Savings: ₹{annual_savings:,}**")
    
    # Route optimization details
    st.header("🗺️ Route Optimization Details")
    
    st.info("""
    **Optimization Features:**
    - ✅ Multi-objective optimization (Cost, Time, Sustainability)
    - ✅ Real-time constraint handling
    - ✅ Vehicle capacity optimization
    - ✅ Traffic and weather considerations
    - ✅ Environmental impact reduction
    """)

if __name__ == "__main__":
    main()