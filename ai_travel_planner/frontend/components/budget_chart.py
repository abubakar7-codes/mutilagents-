import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_budget_chart(budget_data):
    """Create a budget breakdown pie chart"""
    
    fig = px.pie(
        budget_data, 
        values='Amount', 
        names='Category',
        title="Budget Breakdown",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    fig.update_traces(
        textposition='inside', 
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Amount: $%{value}<br>Percentage: %{percent}<extra></extra>'
    )
    
    fig.update_layout(
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="top",
            y=1,
            xanchor="left",
            x=1.01
        ),
        font=dict(size=12)
    )
    
    return fig

def create_budget_bar_chart(budget_data):
    """Create a budget breakdown bar chart"""
    
    fig = px.bar(
        budget_data,
        x='Category',
        y='Amount',
        title="Budget Breakdown by Category",
        color='Amount',
        color_continuous_scale='Blues'
    )
    
    fig.update_layout(
        xaxis_title="Category",
        yaxis_title="Amount ($)",
        showlegend=False
    )
    
    return fig

def create_cost_timeline_chart(daily_costs):
    """Create a timeline chart showing daily costs"""
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=daily_costs['Day'],
        y=daily_costs['Cost'],
        mode='lines+markers',
        name='Daily Cost',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title="Daily Cost Timeline",
        xaxis_title="Day",
        yaxis_title="Cost ($)",
        hovermode='x unified'
    )
    
    return fig
