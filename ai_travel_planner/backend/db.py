import sqlite3
import json
from datetime import datetime
from typing import Dict, List, Optional

class TravelDB:
    def __init__(self, db_path: str = "travel_planner.db"):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        """Initialize the database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS itineraries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                destination TEXT NOT NULL,
                duration INTEGER NOT NULL,
                budget REAL NOT NULL,
                preferences TEXT NOT NULL,
                travel_dates TEXT NOT NULL,
                itinerary_data TEXT NOT NULL,
                total_cost REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_itinerary(self, destination: str, duration: int, budget: float, 
                      preferences: List[str], travel_dates: str, 
                      itinerary_data: Dict, total_cost: float) -> int:
        """Save a new itinerary to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO itineraries 
            (destination, duration, budget, preferences, travel_dates, itinerary_data, total_cost)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            destination, 
            duration, 
            budget, 
            json.dumps(preferences), 
            travel_dates, 
            json.dumps(itinerary_data), 
            total_cost
        ))
        
        itinerary_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return itinerary_id
    
    def get_itinerary(self, itinerary_id: int) -> Optional[Dict]:
        """Retrieve a specific itinerary by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM itineraries WHERE id = ?
        ''', (itinerary_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'id': row[0],
                'destination': row[1],
                'duration': row[2],
                'budget': row[3],
                'preferences': json.loads(row[4]),
                'travel_dates': row[5],
                'itinerary_data': json.loads(row[6]),
                'total_cost': row[7],
                'created_at': row[8]
            }
        return None
    
    def get_all_itineraries(self) -> List[Dict]:
        """Retrieve all saved itineraries"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM itineraries ORDER BY created_at DESC
        ''')
        
        rows = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': row[0],
                'destination': row[1],
                'duration': row[2],
                'budget': row[3],
                'preferences': json.loads(row[4]),
                'travel_dates': row[5],
                'itinerary_data': json.loads(row[6]),
                'total_cost': row[7],
                'created_at': row[8]
            }
            for row in rows
        ]
    
    def delete_itinerary(self, itinerary_id: int) -> bool:
        """Delete an itinerary by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            DELETE FROM itineraries WHERE id = ?
        ''', (itinerary_id,))
        
        deleted = cursor.rowcount > 0
        conn.commit()
        conn.close()
        
        return deleted
