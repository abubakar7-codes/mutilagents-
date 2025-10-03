# AI Travel Planner

A multi-agent AI system for intelligent travel planning using CrewAI framework.

## 🏗️ Project Structure

```
ai_travel_planner/
├── backend/
│   ├── main.py              # FastAPI endpoints
│   ├── crew.py              # CrewAI agents + tasks
│   ├── agents/               # Individual AI agents
│   │   ├── preference_agent.py
│   │   ├── itinerary_agent.py
│   │   ├── budget_agent.py
│   │   └── booking_agent.py
│   ├── db.py                 # Database operations
│   ├── requirements.txt     # Backend dependencies
│   └── Dockerfile           # Backend container
├── frontend/
│   ├── app.py               # Streamlit UI
│   ├── components/          # UI components
│   │   ├── trip_card.py
│   │   └── budget_chart.py
│   ├── requirements.txt     # Frontend dependencies
│   └── Dockerfile           # Frontend container
├── .env.example             # Environment variables template
├── docker-compose.yml       # Docker orchestration
├── requirements.txt         # Main project dependencies
└── README.md               # This file
```

## 🚀 Quick Start

### 1. Environment Setup

```bash
# Clone and navigate to project
cd ai_travel_planner

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your API keys
# GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Run the Application

#### Option A: Local Development

```bash
# Terminal 1: Start Backend
cd backend
python main.py

# Terminal 2: Start Frontend
cd frontend
streamlit run app.py
```

#### Option B: Docker

```bash
# Start all services
docker-compose up --build

# Or run in background
docker-compose up -d --build
```

## 🤖 AI Agents

The system uses 4 specialized AI agents:

1. **Preference Agent**: Analyzes user preferences and creates detailed profiles
2. **Itinerary Agent**: Creates day-by-day travel itineraries
3. **Budget Agent**: Provides cost breakdowns and optimization strategies
4. **Booking Agent**: Offers booking recommendations and logistics

## 🎯 Features

- **Multi-Agent Planning**: Sequential AI agents for comprehensive trip planning
- **Interactive UI**: Beautiful Streamlit interface with real-time updates
- **Budget Optimization**: Smart cost analysis and money-saving tips
- **Visual Analytics**: Charts and graphs for budget and itinerary insights
- **Database Storage**: Save and retrieve previous trip plans
- **Docker Support**: Easy deployment with containerization

## 📊 API Endpoints

- `GET /` - Health check
- `POST /plan-trip` - Create travel plan
- `GET /health` - System status

## 🛠️ Development

### Backend Development

```bash
cd backend
pip install -r requirements.txt
python main.py
```

### Frontend Development

```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

### Database Operations

```python
from db import TravelDB

# Initialize database
db = TravelDB()

# Save itinerary
itinerary_id = db.save_itinerary(...)

# Retrieve itinerary
itinerary = db.get_itinerary(itinerary_id)
```

## 🐳 Docker Deployment

```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f
```

## 🔧 Configuration

### Environment Variables

- `GEMINI_API_KEY`: Google Gemini API key for LLM access
- `API_BASE_URL`: Backend API URL (default: http://localhost:8000 for local, http://backend:8000 for Docker)

### API Configuration

- **Backend**: `http://localhost:8000` (local) or `http://backend:8000` (Docker)
- **Frontend**: `http://localhost:8502` (Docker) or `http://localhost:8501` (local)
- **Database**: `localhost:5432`

## 📝 Usage

1. **Start the application** (backend + frontend)
2. **Open the frontend** in your browser
3. **Fill in trip details** in the sidebar:
   - Destination
   - Duration
   - Budget
   - Travel dates
   - Preferences
4. **Click "Plan My Trip"** to generate your itinerary
5. **View results** in the main interface:
   - Detailed itinerary
   - Budget breakdown
   - Analytics and insights

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Troubleshooting

### Backend-Frontend Connection Issues

If the frontend cannot connect to the backend:

1. **Check if backend is running**:
   ```bash
   # Test backend directly
   curl http://localhost:8000/
   ```

2. **Run connection test**:
   ```bash
   python test_connection.py
   ```

3. **Verify port configuration**:
   - Backend should run on port 8000
   - Frontend should connect to the correct API URL
   - For Docker: use `http://backend:8000`
   - For local: use `http://localhost:8000`

4. **Check environment variables**:
   ```bash
   # For Docker
   echo $API_BASE_URL
   
   # For local development
   export API_BASE_URL=http://localhost:8000
   ```

### Common Issues

- **Port conflicts**: Make sure ports 8000, 8501/8502, and 5432 are available
- **CORS errors**: Backend has CORS enabled for all origins
- **API timeouts**: Increase timeout in frontend if needed
- **Docker networking**: Ensure services can communicate within Docker network

## 🆘 Support

For issues and questions:
1. Check the logs: `docker-compose logs`
2. Verify Gemini API key is set correctly
3. Ensure all dependencies are installed
4. Check network connectivity between services
5. Run `python test_connection.py` to diagnose connection issues
