import streamlit as st
import requests
import json
import os
from datetime import datetime, timedelta
import pandas as pd
import plotly.express as px
from components.trip_card import create_trip_card
from components.budget_chart import create_budget_chart

# Page configuration
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern, user-friendly design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display:none;}
    
    /* Main Header */
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(45deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Sidebar Styling */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        margin: 10px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    /* Form Elements */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e1e5e9;
        padding: 12px 16px;
        font-size: 16px;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stNumberInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e1e5e9;
        padding: 12px 16px;
        font-size: 16px;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-weight: 600;
        font-size: 16px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        padding: 12px 24px;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    /* Cards */
    .trip-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 20px;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .success-message {
        background: linear-gradient(45deg, #4CAF50, #45a049);
        color: white;
        padding: 1.5rem;
        border-radius: 16px;
        border: none;
        box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3);
        font-weight: 500;
    }
    
    .error-message {
        background: linear-gradient(45deg, #f44336, #d32f2f);
        color: white;
        padding: 1.5rem;
        border-radius: 16px;
        border: none;
        box-shadow: 0 4px 15px rgba(244, 67, 54, 0.3);
        font-weight: 500;
    }
    
    /* Metrics */
    .metric-card {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        padding: 1.5rem;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Loading Spinner */
    .stSpinner {
        color: #667eea;
    }
    
    /* Checkboxes */
    .stCheckbox > label > div {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 8px;
        padding: 8px 12px;
        margin: 4px 0;
        transition: all 0.3s ease;
    }
    
    .stCheckbox > label > div:hover {
        background: rgba(102, 126, 234, 0.1);
        transform: translateX(4px);
    }
    
    /* Slider */
    .stSlider > div > div > div {
        background: linear-gradient(45deg, #667eea, #764ba2);
    }
    
    /* Date Input */
    .stDateInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e1e5e9;
        padding: 12px 16px;
        font-size: 16px;
    }
    
    /* Main Content Area */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        
        .trip-card {
            padding: 1rem;
            margin: 0.5rem 0;
        }
    }
</style>
""", unsafe_allow_html=True)

# API Configuration - Use environment variable or default to localhost for development
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

def main():
    # Enhanced header with better styling
    st.markdown('<h1 class="main-header">✈️ AI Travel Planner</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: rgba(255,255,255,0.8); margin-bottom: 2rem;">Plan your perfect trip with AI-powered recommendations</p>', unsafe_allow_html=True)
    
    # Enhanced sidebar with better organization
    with st.sidebar:
        st.markdown('<div class="trip-card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Plan Your Dream Trip")
        st.markdown("Fill in the details below and let our AI agents create your perfect itinerary!")
        
        # Trip details form with better labels
        st.markdown("#### 📍 Destination")
        destination = st.text_input(
            "Where do you want to go?", 
            placeholder="e.g., Paris, Tokyo, New York, Bali...",
            help="Enter your dream destination"
        )
        
        st.markdown("#### ⏰ Trip Duration")
        duration = st.slider(
            "How many days?", 
            1, 30, 7,
            help="Select the number of days for your trip"
        )
        
        st.markdown("#### 💰 Budget")
        budget = st.number_input(
            "What's your budget?", 
            min_value=100, max_value=50000, value=2000, step=100,
            help="Enter your total budget in USD"
        )
        
        # Travel dates with better layout
        st.markdown("#### 📅 Travel Dates")
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input(
                "Start Date", 
                value=datetime.now() + timedelta(days=30),
                help="When do you want to start your trip?"
            )
        with col2:
            end_date = st.date_input(
                "End Date", 
                value=start_date + timedelta(days=duration),
                help="When do you want to return?"
            )
        
        # Enhanced preferences section
        st.markdown("#### 🎨 What interests you?")
        st.markdown("Select all that apply:")
        
        preferences = []
        
        # Create a grid layout for preferences
        col1, col2 = st.columns(2)
        
        with col1:
            if st.checkbox("🏛️ Cultural Sites", help="Museums, historical sites, art galleries"):
                preferences.append("cultural")
            if st.checkbox("🍽️ Food & Dining", help="Local cuisine, restaurants, food tours"):
                preferences.append("food")
            if st.checkbox("🏔️ Nature & Outdoors", help="Hiking, parks, natural attractions"):
                preferences.append("nature")
            if st.checkbox("🛍️ Shopping", help="Markets, malls, local shops"):
                preferences.append("shopping")
        
        with col2:
            if st.checkbox("🎭 Nightlife", help="Bars, clubs, evening entertainment"):
                preferences.append("nightlife")
            if st.checkbox("🏖️ Relaxation", help="Beaches, spas, peaceful activities"):
                preferences.append("relaxation")
            if st.checkbox("🎯 Adventure", help="Extreme sports, outdoor activities"):
                preferences.append("adventure")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Enhanced plan trip button
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🚀 Plan My Perfect Trip", type="primary", use_container_width=True):
            if destination and preferences:
                plan_trip(destination, duration, budget, preferences, start_date, end_date)
            else:
                st.error("⚠️ Please fill in destination and select at least one preference!")
        
        # Add helpful tips
        st.markdown("---")
        st.markdown("### 💡 Tips")
        st.markdown("• Be specific about your destination")
        st.markdown("• Select multiple interests for better recommendations")
        st.markdown("• Our AI will create a personalized itinerary just for you!")

    # Main content area
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Itinerary", "💰 Budget", "📊 Analytics", "📝 Booking Guide"])
    
    with tab1:
        display_itinerary()
    
    with tab2:
        display_budget()
    
    with tab3:
        display_analytics()
    
    with tab4:
        display_booking_guide()

def plan_trip(destination, duration, budget, preferences, start_date, end_date):
    """Send trip planning request to the backend API with enhanced user feedback"""
    
    # Show progress steps
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Step 1: Preparing request
        progress_bar.progress(20)
        status_text.text("🔄 Preparing your trip request...")
        
        # Prepare request data
        request_data = {
            "destination": destination,
            "duration": duration,
            "budget": budget,
            "preferences": preferences,
            "travel_dates": f"{start_date} to {end_date}"
        }
        
        # Step 2: Connecting to AI agents
        progress_bar.progress(40)
        status_text.text("🤖 Connecting to AI travel agents...")
        
        # Make API request
        response = requests.post(f"{API_BASE_URL}/plan-trip", json=request_data, timeout=60)
        
        # Step 3: Processing response
        progress_bar.progress(80)
        status_text.text("📝 Processing AI recommendations...")
        
        if response.status_code == 200:
            result = response.json()
            
            # Store result in session state
            st.session_state.trip_result = result
            st.session_state.destination = destination
            st.session_state.duration = duration
            st.session_state.budget = budget
            
            # Step 4: Complete
            progress_bar.progress(100)
            status_text.text("✅ Trip planning complete!")
            
            # Success message with better styling
            st.markdown("""
            <div class="success-message">
                <h3>🎉 Your Perfect Trip is Ready!</h3>
                <p>Our AI agents have created a personalized itinerary for your {duration}-day trip to {destination}!</p>
            </div>
            """.format(duration=duration, destination=destination), unsafe_allow_html=True)
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            st.rerun()
        else:
            progress_bar.empty()
            status_text.empty()
            st.markdown(f"""
            <div class="error-message">
                <h3>⚠️ Planning Error</h3>
                <p>Error planning trip: {response.text}</p>
            </div>
            """, unsafe_allow_html=True)
                
    except requests.exceptions.ConnectionError:
        progress_bar.empty()
        status_text.empty()
        st.markdown("""
        <div class="error-message">
            <h3>❌ Connection Error</h3>
            <p>Cannot connect to the backend API. Please make sure the server is running.</p>
        </div>
        """, unsafe_allow_html=True)
    except requests.exceptions.Timeout:
        progress_bar.empty()
        status_text.empty()
        st.markdown("""
        <div class="error-message">
            <h3>⏰ Timeout Error</h3>
            <p>The AI agents are taking longer than expected. Please try again.</p>
        </div>
        """, unsafe_allow_html=True)
    except Exception as e:
        progress_bar.empty()
        status_text.empty()
        st.markdown(f"""
        <div class="error-message">
            <h3>❌ Unexpected Error</h3>
            <p>An error occurred: {str(e)}</p>
        </div>
        """, unsafe_allow_html=True)

def display_itinerary():
    """Display the planned itinerary with enhanced styling"""
    if 'trip_result' in st.session_state:
        result = st.session_state.trip_result
        
        # Enhanced header with trip summary
        st.markdown(f"""
        <div class="trip-card">
            <h2>🗺️ Your {st.session_state.destination} Adventure</h2>
            <p><strong>Duration:</strong> {st.session_state.duration} days | <strong>Budget:</strong> ${st.session_state.budget:,}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Display itinerary details
        if 'itinerary' in result:
            st.markdown("### 📅 Your Personalized Itinerary")
            st.markdown("---")
            
            # Display the itinerary content as markdown instead of JSON
            itinerary_content = result['itinerary']
            if isinstance(itinerary_content, str):
                # Wrap content in a styled container
                st.markdown(f"""
                <div class="trip-card">
                    {itinerary_content}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.json(itinerary_content)
        
        # Display recommendations in a better format
        if 'recommendations' in result:
            st.markdown("### 💡 AI Recommendations")
            st.markdown("---")
            
            for i, rec in enumerate(result['recommendations'], 1):
                st.markdown(f"""
                <div class="trip-card" style="margin: 0.5rem 0; padding: 1rem;">
                    <strong>{i}.</strong> {rec}
                </div>
                """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="trip-card" style="text-align: center; padding: 3rem;">
            <h3>👈 Start Planning Your Trip!</h3>
            <p>Use the sidebar to enter your destination and preferences, then let our AI agents create your perfect itinerary!</p>
            <p style="font-size: 2rem;">✈️</p>
        </div>
        """, unsafe_allow_html=True)

def display_budget():
    """Display budget breakdown with enhanced styling"""
    if 'trip_result' in st.session_state:
        result = st.session_state.trip_result
        
        st.markdown("### 💰 Smart Budget Analysis")
        st.markdown("---")
        
        # Budget summary cards
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>💰 Total Budget</h3>
                <h2 style="color: #667eea;">${st.session_state.budget:,}</h2>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            estimated_cost = result.get('total_cost', 0)
            st.markdown(f"""
            <div class="metric-card">
                <h3>📊 Estimated Cost</h3>
                <h2 style="color: #764ba2;">${estimated_cost:,.0f}</h2>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            remaining = st.session_state.budget - result.get('total_cost', 0)
            color = "#4CAF50" if remaining >= 0 else "#f44336"
            st.markdown(f"""
            <div class="metric-card">
                <h3>💵 Remaining</h3>
                <h2 style="color: {color};">${remaining:,.0f}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display the detailed budget information from Gemini LLM
        if 'itinerary' in result and isinstance(result['itinerary'], str):
            # Extract budget information from the itinerary content
            itinerary_content = result['itinerary']
            if "Budget Breakdown" in itinerary_content or "budget" in itinerary_content.lower():
                st.markdown("### 📊 AI-Powered Budget Analysis")
                st.markdown(f"""
                <div class="trip-card">
                    {itinerary_content}
                </div>
                """, unsafe_allow_html=True)
            else:
                # Fallback to default budget chart
                st.markdown("### 📈 Budget Distribution")
                budget_data = {
                    'Category': ['Flights', 'Accommodation', 'Food', 'Activities', 'Transport', 'Shopping'],
                    'Amount': [400, 600, 300, 200, 100, 200],
                    'Percentage': [20, 30, 15, 10, 5, 10]
                }
                
                # Display budget chart
                fig = create_budget_chart(budget_data)
                st.plotly_chart(fig, use_container_width=True)
        else:
            # Fallback to default budget chart
            st.markdown("### 📈 Budget Distribution")
            budget_data = {
                'Category': ['Flights', 'Accommodation', 'Food', 'Activities', 'Transport', 'Shopping'],
                'Amount': [400, 600, 300, 200, 100, 200],
                'Percentage': [20, 30, 15, 10, 5, 10]
            }
            
            # Display budget chart
            fig = create_budget_chart(budget_data)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.markdown("""
        <div class="trip-card" style="text-align: center; padding: 3rem;">
            <h3>💰 Budget Planning</h3>
            <p>Plan your trip to see detailed budget analysis and cost breakdowns!</p>
            <p style="font-size: 2rem;">💳</p>
        </div>
        """, unsafe_allow_html=True)

def display_analytics():
    """Display travel analytics and insights with enhanced styling"""
    st.markdown("### 📊 Travel Analytics & Insights")
    st.markdown("---")
    
    if 'trip_result' in st.session_state:
        # Enhanced analytics cards
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>🎯 Destination</h3>
                <h2 style="color: #667eea;">{st.session_state.destination}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>⏰ Duration</h3>
                <h2 style="color: #764ba2;">{st.session_state.duration} days</h2>
            </div>
            """, unsafe_allow_html=True)
        
        col3, col4 = st.columns(2)
        
        with col3:
            cost_per_day = st.session_state.budget / st.session_state.duration
            st.markdown(f"""
            <div class="metric-card">
                <h3>💰 Cost per Day</h3>
                <h2 style="color: #4CAF50;">${cost_per_day:,.0f}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <h3>📊 Total Budget</h3>
                <h2 style="color: #f44336;">${st.session_state.budget:,}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Analytics data table
        st.markdown("### 📈 Trip Summary")
        analytics_data = {
            'Metric': ['Destination', 'Duration', 'Total Budget', 'Cost per Day'],
            'Value': [
                st.session_state.destination,
                f"{st.session_state.duration} days",
                f"${st.session_state.budget:,}",
                f"${st.session_state.budget / st.session_state.duration:,.0f}"
            ]
        }
        
        df = pd.DataFrame(analytics_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Cost efficiency chart
        st.markdown("### 📊 Cost Analysis")
        fig = px.bar(
            df, 
            x='Metric', 
            y='Value',
            title="Trip Cost Breakdown",
            color='Value',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.markdown("""
        <div class="trip-card" style="text-align: center; padding: 3rem;">
            <h3>📊 Analytics Dashboard</h3>
            <p>Plan your trip to see detailed analytics and insights!</p>
            <p style="font-size: 2rem;">📈</p>
        </div>
        """, unsafe_allow_html=True)

def display_booking_guide():
    """Display booking recommendations and travel logistics with enhanced styling"""
    st.markdown("### 📝 Smart Booking Guide & Travel Logistics")
    st.markdown("---")
    
    if 'trip_result' in st.session_state:
        result = st.session_state.trip_result
        
        # Display booking recommendations from Gemini LLM
        if 'itinerary' in result and isinstance(result['itinerary'], str):
            itinerary_content = result['itinerary']
            if "Booking" in itinerary_content or "booking" in itinerary_content.lower():
                st.markdown("### 🎯 AI-Powered Booking Recommendations")
                st.markdown(f"""
                <div class="trip-card">
                    {itinerary_content}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="trip-card" style="text-align: center; padding: 2rem;">
                    <h3>📋 Booking Guide</h3>
                    <p>Booking recommendations will be displayed here after planning your trip.</p>
                    <p>Our AI agents will provide comprehensive booking tips and logistics information!</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="trip-card" style="text-align: center; padding: 2rem;">
                <h3>📋 Booking Guide</h3>
                <p>Booking recommendations will be displayed here after planning your trip.</p>
                <p>Our AI agents will provide comprehensive booking tips and logistics information!</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="trip-card" style="text-align: center; padding: 3rem;">
            <h3>📝 Booking & Logistics Guide</h3>
            <p>Plan your trip to get personalized booking recommendations and travel logistics!</p>
            <p style="font-size: 2rem;">📋</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
