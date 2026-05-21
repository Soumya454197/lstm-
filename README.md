# 🌱 Carbon Footprint Analyzer (AI + NLP)

An intelligent system that analyzes user inputs using **Natural Language Processing (NLP)** and a **pre-trained machine learning model** to estimate carbon footprint, identify emission hotspots, and provide actionable AI-driven recommendations.

---

## 🚀 Features

- 🧠 **NLP-based Input Processing**
  - Understands user activities from natural language
  - Converts text into structured data for analysis

- 🤖 **Pre-trained ML Model**
  - Uses a trained model (`carbon_nlp_model.pkl`) to estimate carbon emissions

- 📊 **Carbon Footprint Calculation**
  - Calculates estimated carbon emissions based on user inputs

- 🔥 **Hotspot Detection**
  - Identifies major contributors (transport, energy, food, etc.)

- 💡 **AI Recommendations**
  - Suggests personalized ways to reduce carbon footprint

---

## 📁 Project Structure
Carbon
│
├── app/ # Core backend application
│ ├── routes/ # API routes
│ └── services/ # NLP & AI logic
│
├── frontend/ # Frontend HTML files
│ ├── ai_suggestions.html
│ ├── profile.html
│ └── real-world-scanner.html
│
├── carbon_nlp_model.pkl # Pre-trained ML model
├── analysis_response_builder.py # Builds AI responses
├── main.py # Main backend entry point
├── front.html # Main UI
├── training_data.csv # Dataset used for training
├── train_model.py # Model training script
├── test_*.py # API & auth test files
├── requirements.text # Dependencies
└── .env # Environment variables (NOT for public sharing)


---

## ⚙️ How It Works

1. User provides input (e.g., daily activities)
2. NLP model processes and extracts meaningful data
3. Pre-trained model predicts carbon footprint
4. System:
   - Calculates total emissions
   - Detects high-impact areas (hotspots)
   - Generates AI-based recommendations

---

## 🧪 Example Use Case

**Input:**

"I travel 10 km daily by car and use AC for 8 hours"


**Output:**
- Estimated CO₂ emissions
- Identified hotspot: Transportation, Electricity
- Suggestions:
  - Use public transport
  - Optimize AC usage
  - Switch to energy-efficient appliances

---

## 🛠️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/Carbon-Footprint-analyzer-2026.git
cd Carbon-Footprint-analyzer-2026
2. Install dependencies
pip install -r requirements.text
3. Run the backend
python main.py
4. Open frontend

Open front.html in your browser

🔐 Environment Variables

Create a .env file:

DATABASE_URL=your_database_url
GEMINI_API_KEY=your_api_key

⚠️ Important: Never upload .env to GitHub.

🧠 Technologies Used
Python
NLP (Natural Language Processing)
Machine Learning (Pre-trained model)
HTML/CSS (Frontend)
FastAPI / Flask (Backend)
