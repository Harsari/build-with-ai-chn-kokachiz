# Smart Farming Dashboard 🌾

A modern, AI-powered Smart Farming Dashboard designed to empower farmers with real-time insights, intelligent crop disease detection, localized market trends, and smart irrigation.

## 🌟 Key Features

- **Real-Time Sensor Dashboard**: Monitors soil moisture, environmental humidity, and temperature.
- **Smart Irrigation Module**: Analyzes real-time moisture against specific crop moisture targets to automatically suggest Pump `ON`/`OFF` statuses.
- **AI Agronomy Advice (`✨`)**: Uses your farm's active sensor data and local weather conditions to generate highly contextual, real-time AI agricultural advice.
- **AI Crop Disease Detection**: Allows farmers to upload images of their crop leaves, which are then scanned by AI to return a disease diagnosis and treatment steps.
- **AI Farm Assistant Chatbot**: A highly accessible virtual Agronomist that is always online to answer any farm-related questions using your farm's unique context.
- **Predictive Analytics**: Integrated predictive charts (Chart.js) comparing future crop yield volumes against historic data, and dynamic market pricing depending on regional states (Punjab, Maharashtra, UP, etc.).
- **Live Weather Integration**: Real-time localized weather updates and advanced rain prediction based on sensor environment drops and humidity levels.

## 🛠 Tech Stack

**Frontend**
- HTML5 & Vanilla CSS (Responsive, Modern UI)
- Vanilla JavaScript
- Chart.js (for Analytical charts)

**Backend**
- Python 3
- FastAPI (High-performance API framework)
- Pillow (for image processing)
- Custom AI Integrations (for Assistant, Disease Predictor, and Recommendations)

## 🚀 Getting Started

### Prerequisites
- Python 3.8+ installed
- API Keys for Google Gemini (Optional depending on backend config) and Weather API

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Harsari/build-with-ai-chn-kokachiz.git
   cd smart-farming-backend
   ```

2. **Setup the Backend:**
   Install backend dependencies (it is recommended to use a virtual environment):
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the root directory and configure your keys:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   WEATHER_API_KEY=your_weather_api_key_here
   ```

4. **Run the Backend Server:**
   ```bash
   uvicorn main:app --reload
   ```
   The backend will now be locally running at `http://127.0.0.1:8000`

5. **Run the Frontend (Dashboard):**
   Simply open `index.html` in your web browser. Or, properly serve it by opening a separate terminal and running:
   ```bash
   python -m http.server 8000
   ```

## 👨‍💻 Developed By

This project was built with the overarching aim of optimizing agricultural workflows and scaling modern tech to those who feed the world.

**Developers**: Allen, Alsabith, Harsh  
**Contact Email**: humlogcec@gmail.com
