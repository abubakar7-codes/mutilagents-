import streamlit as st
from datetime import datetime

def create_trip_card(destination, duration, budget, start_date, end_date, preferences):
    """Create a beautiful trip card component"""
    
    card_html = f"""
    <div class="trip-card">
        <h3>✈️ {destination}</h3>
        <p><strong>Duration:</strong> {duration} days</p>
        <p><strong>Dates:</strong> {start_date} to {end_date}</p>
        <p><strong>Budget:</strong> ${budget:,}</p>
        <p><strong>Preferences:</strong> {', '.join(preferences)}</p>
        <p><strong>Created:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
    </div>
    """
    
    return st.markdown(card_html, unsafe_allow_html=True)

def create_saved_trip_card(trip_data):
    """Create a card for saved trips"""
    
    preferences = trip_data.get('preferences', [])
    if isinstance(preferences, str):
        preferences = [preferences]
    
    card_html = f"""
    <div class="trip-card">
        <h3>🗺️ {trip_data.get('destination', 'Unknown')}</h3>
        <p><strong>Duration:</strong> {trip_data.get('duration', 0)} days</p>
        <p><strong>Budget:</strong> ${trip_data.get('budget', 0):,}</p>
        <p><strong>Total Cost:</strong> ${trip_data.get('total_cost', 0):,.0f}</p>
        <p><strong>Preferences:</strong> {', '.join(preferences)}</p>
        <p><strong>Created:</strong> {trip_data.get('created_at', 'Unknown')}</p>
    </div>
    """
    
    return st.markdown(card_html, unsafe_allow_html=True)
