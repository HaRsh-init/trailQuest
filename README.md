# 🏔️ Trail Quest

> Discover mountain trails and offbeat destinations across India

A FastAPI-powered REST API that helps adventure seekers find perfect trails, offbeat places, and get AI-generated insights about their destinations.

---

## ✨ Features

- 🥾 **Trail Discovery** - Browse and filter mountain trails by difficulty level and region
- 🎯 **AI-Generated Narratives** - Get engaging stories about each trail powered by GROQ AI
- 🏞️ **Offbeat Places** - Explore hidden gems and lesser-known destinations
- 🔍 **Smart Filtering** - Filter trails and places by region, difficulty, and crowd levels
- 📍 **Comprehensive Data** - Curated collection of trails and destinations across India
- ⚡ **Fast & Reliable** - Built with FastAPI for high performance

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Virtual Environment
- GROQ API Key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/HaRsh-init/trailQuest.git
   cd trailQuest
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   echo GROQ_API_KEY=your_groq_api_key_here > .env
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

   The API will be available at `http://localhost:8000`

---

## 📚 API Endpoints

### Trails

- **GET `/trails`** - Get all trails
  - Query Parameters:
    - `difficulty` (optional): Filter by difficulty level
    - `region` (optional): Filter by region
  
- **GET `/trails/{trail_id}`** - Get a specific trail

- **GET `/trails/{trail_id}/narrative`** - Get AI-generated narrative for a trail

### Offbeat Places

- **GET `/offbeat`** - Get all offbeat places
  - Query Parameters:
    - `region` (optional): Filter by region
    - `crowd_level` (optional): Filter by crowd level

- **GET `/offbeat/{place_id}`** - Get a specific offbeat place

### Suggestions

- **GET `/suggest`** - Get trail suggestions (details in docs)

---

## 📁 Project Structure

```
trailquest/
├── main.py                 # Application entry point
├── app/
│   ├── __init__.py
│   ├── data/
│   │   ├── trails.json     # Trail data
│   │   └── offbeat.json    # Offbeat places data
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py      # Pydantic models
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── trails.py       # Trail endpoints
│   │   ├── offbeat.py      # Offbeat places endpoints
│   │   └── suggest.py      # Suggestion endpoints
│   └── services/
│       ├── __init__.py
│       ├── ai_services.py  # AI/GROQ integration
│       └── data_services.py # Data handling
├── .env                    # Environment variables
├── .gitignore
└── requirements.txt        # Project dependencies
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [GROQ Console](https://console.groq.com)

---

## 📖 API Documentation

Once the application is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## 🛠️ Development

### Running Tests
```bash
pytest
```

### Code Style
The project follows Python PEP 8 standards.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👤 Author

**Harsh**
- GitHub: [@HaRsh-init](https://github.com/HaRsh-init)

---

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- AI powered by [GROQ](https://groq.com/)
- Trail data sourced from various hiking communities

---

## 🐛 Bug Reports & Feedback

Found a bug? Have a suggestion? Please [open an issue](https://github.com/HaRsh-init/trailQuest/issues)

---

## 🗺️ Roadmap

- [ ] Mobile app
- [ ] User authentication & saved favorites
- [ ] Trail difficulty calculator
- [ ] Community reviews and ratings
- [ ] Trail photos gallery
- [ ] Weather integration

---

**Happy Trekking! 🥾⛰️**
