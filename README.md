# QuickCare - AI-Powered Emergency Healthcare Navigator

![QuickCare Logo](https://img.shields.io/badge/QuickCare-Healthcare%20Navigator-blue)
![Python Version](https://img.shields.io/badge/python-3.9%2B-brightgreen)
![Flask](https://img.shields.io/badge/flask-2.3.3-green)
![Status](https://img.shields.io/badge/status-active-success)

## Overview

**QuickCare** is an AI-powered Emergency Healthcare Navigator that helps users understand the urgency of their health symptoms, find appropriate medical departments, access basic first-aid guidance, and make informed healthcare decisions quickly.

The platform is designed to provide fast, accessible guidance during health concerns and emergencies, combining artificial intelligence with medical knowledge in a user-friendly interface.

### Key Features

- **⚡ Symptom Urgency Assessment** - AI-powered evaluation of symptom severity (1-5 scale)
- **🏥 Department Finder** - Recommendations for appropriate medical departments/specialists
- **🚑 First-Aid Guidance** - Quick first-aid instructions and immediate care steps
- **🧠 Decision Support** - Comprehensive guidance on next steps and emergency warning signs
- **📊 Interaction Logging** - Detailed logs of all assessments for review and debugging
- **🔒 Privacy-Focused** - File-based storage with complete data control

---

## Table of Contents

1. [Requirements](#requirements)
2. [Project Structure](#project-structure)
3. [Quick Start Guide](#quick-start-guide)
4. [Configuration](#configuration)
5. [Usage](#usage)
6. [API Documentation](#api-documentation)
7. [Logging](#logging)
8. [Troubleshooting](#troubleshooting)
9. [Features Explained](#features-explained)
10. [Future Enhancements](#future-enhancements)
11. [Safety & Disclaimer](#safety--disclaimer)

---

## Requirements

### System Requirements
- **Python**: 3.9 or higher
- **Operating System**: Windows, macOS, or Linux
- **Memory**: Minimum 512 MB RAM
- **Internet**: Required for Google Gemini API

### Python Dependencies
- Flask 2.3.3 - Web framework
- google-generativeai 0.3.0 - Gemini API client
- python-dotenv 1.0.0 - Environment variable management
- Flask-Cors 4.0.0 - CORS support
- Werkzeug 2.3.7 - WSGI utilities

---

## Project Structure

```
quickcare/
├── app/
│   ├── __init__.py                 # Flask app factory & logging setup
│   ├── main.py                     # Flask routes and endpoints
│   ├── ai_engine.py                # Google Gemini API integration
│   ├── healthcare_logic.py         # Core assessment logic
│   ├── data_handler.py             # JSON file I/O
│   └── templates/
│       ├── index.html              # Home page
│       ├── symptom_checker.html    # Assessment form
│       ├── results.html            # Results display
│       ├── about.html              # About page
│       └── error.html              # Error page
├── data/
│   ├── medical_departments.json    # Reference data
│   ├── first_aid_guides.json       # First-aid knowledge base
│   └── user_interactions.json      # Logged interactions
├── logs/
│   └── quickcare.log               # Application logs
├── venv/                           # Virtual environment (created during setup)
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── run.py                          # Application entry point
├── .env.example                    # Environment template
├── .env                            # Environment variables (user created)
└── README.md                       # This file
```

---

## Quick Start Guide

### 1. Clone or Download the Project

```bash
# If you have the project as a zip file, extract it
unzip quickcare.zip
cd quickcare
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt when activated.

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Verify installation:
```bash
pip list
```

You should see all packages from `requirements.txt` listed.

### 4. Configure Google Gemini API

**Step 1:** Get your API key
- Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
- Click "Create API Key"
- Copy your API key

**Step 2:** Set up .env file
```bash
# Copy the example file
cp .env.example .env        # macOS/Linux
# OR
copy .env.example .env      # Windows
```

**Step 3:** Edit .env file
```
GEMINI_API_KEY=your_api_key_here
FLASK_ENV=development
FLASK_DEBUG=True
LOG_LEVEL=INFO
```

Replace `your_api_key_here` with your actual API key (don't use quotes).

### 5. Run the Application

```bash
python run.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### 6. Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

### 7. Stop the Application

Press `CTRL+C` in the terminal to stop the server.

---

## Configuration

### Environment Variables (.env file)

| Variable | Default | Description |
|----------|---------|-------------|
| `GEMINI_API_KEY` | (required) | Google Gemini API key |
| `FLASK_ENV` | development | Flask environment (development/production) |
| `FLASK_DEBUG` | True | Enable debug mode |
| `SECRET_KEY` | dev-secret-key | Session secret (change in production) |
| `LOG_LEVEL` | INFO | Logging level (DEBUG/INFO/WARNING/ERROR) |

### Config File (config.py)

The `config.py` file contains all application configuration. You can modify:
- Log file size limits
- Log rotation settings
- Data file locations
- Flask settings

---

## Usage

### 1. Home Page

- **URL:** http://localhost:5000/
- **Features:**
  - App overview and features
  - Quick start button
  - Medical disclaimer

### 2. Symptom Checker

- **URL:** http://localhost:5000/symptom-checker
- **Instructions:**
  1. Describe your symptoms in detail (at least 10 characters)
  2. Click "Get Assessment"
  3. Wait for AI analysis

**Example Symptoms:**
- "I have severe headache with fever and stiff neck for 3 hours"
- "Sudden chest pain radiating to left arm, shortness of breath"
- "Persistent cough for 2 weeks with green phlegm"

### 3. Results Page

- **Displays:**
  - Urgency level (1-5 with description)
  - Recommended medical departments
  - First-aid guidance and immediate actions
  - Next steps and action priority
  - Emergency warning signs to watch

### 4. About Page

- **URL:** http://localhost:5000/about
- **Contains:** Full app overview, features, disclaimer, emergency signs

---

## API Documentation

### 1. Assess Symptoms

**Endpoint:** `POST /api/assess`

**Request:**
```json
{
    "symptoms": "Describe your symptoms in detail"
}
```

**Response:**
```json
{
    "success": true,
    "assessment": {
        "urgency_assessment": {
            "urgency_level": 3,
            "reasoning": "Moderate urgency due to...",
            "is_emergency": false,
            "recommendation": "Visit urgent care within 2-4 hours"
        },
        "department_recommendation": {
            "primary_department": "Emergency Medicine",
            "secondary_departments": ["Cardiology"],
            "specialist_type": "Emergency Physician"
        },
        "first_aid_guidance": {
            "immediate_actions": ["..."],
            "do_not": ["..."],
            "when_to_call_emergency": "..."
        },
        "decision_support": {
            "action_priority": "HIGH - SEEK URGENT CARE",
            "recommended_action": ["..."],
            "emergency_warning_signs": ["..."]
        }
    }
}
```

**Example cURL:**
```bash
curl -X POST http://localhost:5000/api/assess \
  -H "Content-Type: application/json" \
  -d '{"symptoms": "severe headache with fever"}'
```

### 2. Get Departments

**Endpoint:** `GET /api/departments`

**Response:**
```json
{
    "success": true,
    "departments": {
        "critical": ["Emergency Medicine", "ICU", ...],
        "urgent": ["Cardiology", "Neurology", ...],
        "moderate": ["Orthopedics", "Dermatology", ...],
        "mild": ["General Practice", ...]
    }
}
```

### 3. Get First-Aid Guidance

**Endpoint:** `GET /api/first-aid/<condition>`

**Example:** `GET /api/first-aid/severe-bleeding`

**Response:**
```json
{
    "success": true,
    "first_aid": {
        "condition": "severe-bleeding",
        "immediate_actions": ["Stop bleeding by applying pressure", ...],
        "do_not": ["Don't remove embedded objects", ...],
        "when_to_call_emergency": "If bleeding doesn't stop after 10 minutes"
    }
}
```

### 4. Health Check

**Endpoint:** `GET /health`

**Response:**
```json
{
    "status": "healthy",
    "service": "QuickCare"
}
```

---

## Logging

### Log Location

- **File:** `logs/quickcare.log`
- **Console:** Terminal output

### Log Format

```
2024-06-04 10:30:45 - app - INFO - Home page accessed
2024-06-04 10:31:12 - app.ai_engine - INFO - Calling Gemini API for urgency assessment
```

### Log Levels

| Level | Severity | Usage |
|-------|----------|-------|
| DEBUG | Low | Detailed diagnostic information |
| INFO | Low | Confirmation that things are working |
| WARNING | Medium | Warning about potential issues |
| ERROR | High | Error that needs attention |

### Viewing Logs

**Real-time (while app is running):**
- Check terminal output where `python run.py` is executed

**After app stops:**
```bash
# View entire log
type logs\quickcare.log          # Windows
cat logs/quickcare.log           # macOS/Linux

# View last 20 lines
powershell -Command "Get-Content logs\quickcare.log -Tail 20"  # Windows
tail -20 logs/quickcare.log      # macOS/Linux

# Search for errors
findstr "ERROR" logs\quickcare.log              # Windows
grep "ERROR" logs/quickcare.log                 # macOS/Linux
```

### Log Rotation

- **Max File Size:** 10 MB
- **Backup Count:** 10 files
- **Automatic:** Old logs are archived as `quickcare.log.1`, `.2`, etc.

---

## Troubleshooting

### Issue: "GEMINI_API_KEY is not set"

**Solution:**
1. Verify `.env` file exists in project root
2. Check that `GEMINI_API_KEY=your_key` is set
3. Ensure no quotes around the key
4. Restart the application

**Verify .env file:**
```bash
type .env          # Windows
cat .env           # macOS/Linux
```

### Issue: "Module not found" errors

**Solution:**
```bash
# Activate virtual environment
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux

# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Verify
pip list
```

### Issue: "Port 5000 already in use"

**Solution 1:** Stop other applications using port 5000

**Solution 2:** Run on different port
```bash
# Edit run.py, change port=5000 to port=5001
python run.py
# Access: http://localhost:5001
```

### Issue: AI assessment returns fallback response

**Possible causes:**
1. API key is invalid
2. Rate limit exceeded
3. Internet connection issue

**Solution:**
1. Verify API key is correct in `.env`
2. Wait 60 seconds before retrying
3. Check internet connection
4. Review logs for detailed error: `grep "ERROR" logs/quickcare.log`

### Issue: Data files not found

**Solution:** Run the app once to auto-generate them
```bash
python run.py
# Visit http://localhost:5000
# This creates data/medical_departments.json, first_aid_guides.json, etc.
```

### Issue: Slow response from AI

**Possible causes:**
1. Network latency
2. API is processing complex request
3. High server load

**Solution:**
- Wait for response (typically 2-5 seconds)
- Provide more concise symptom descriptions
- Check internet connection

---

## Features Explained

### 1. Symptom Urgency Assessment

**How it works:**
1. User describes symptoms
2. AI analyzes severity on scale 1-5
3. Returns reasoning and immediate recommendation

**Urgency Levels:**
- **Level 1-2:** Low urgency - Monitor at home, schedule appointment
- **Level 3:** Moderate urgency - Seek care today or tomorrow
- **Level 4:** High urgency - Go to ER/Urgent Care
- **Level 5:** Critical - Call emergency services immediately

### 2. Department Matching

**Based on:**
- Symptom description
- Urgency level
- Medical specialty knowledge

**Returns:**
- Primary recommended department
- Secondary departments
- Specialist type to see

### 3. First-Aid Guidance

**Source:**
1. Local knowledge base (pre-defined conditions)
2. AI generation (custom conditions)

**Includes:**
- Immediate actions to take
- What NOT to do
- When to call emergency

### 4. Decision Support

**Compiles:**
- Action priority level
- Step-by-step recommendations
- Emergency warning signs to watch
- Time-sensitive guidance

### 5. Interaction Logging

**Captures:**
- Symptoms reported
- Urgency level assigned
- Complete assessment results
- Timestamp of assessment

**Location:** `data/user_interactions.json`

**View interactions:**
```bash
# Pretty print JSON
python -c "import json; print(json.dumps(json.load(open('data/user_interactions.json')), indent=2))"
```

---

## Future Enhancements

### Phase 2: CLI Interface
- Command-line interface for headless operation
- Batch assessment capabilities
- Exported reports

### Phase 3: Database Integration
- SQLite/PostgreSQL for persistent storage
- User accounts and history
- Advanced analytics

### Phase 4: Mobile & Deployment
- Mobile web responsive design (already implemented)
- Docker containerization
- Cloud deployment (Google Cloud Run, AWS Lambda)

### Phase 5: Advanced Features
- Multi-language support
- Voice input for symptoms
- Integration with health records
- Appointment booking integration

---

## Safety & Disclaimer

### ⚠️ Important Medical Disclaimer

**QuickCare is NOT a medical professional and does NOT provide medical advice.**

This application:
- Is for **informational purposes only**
- Is **NOT a substitute** for professional medical advice, diagnosis, or treatment
- Should **NOT be relied upon** as the sole basis for healthcare decisions
- Complements, but does **NOT replace**, in-person medical evaluation

### When to Seek Emergency Care Immediately

**Call emergency services (911, 999, 112, etc.) if you experience:**
- Difficulty breathing or shortness of breath
- Chest pain or pressure
- Loss of consciousness or fainting
- Severe bleeding
- Severe allergic reaction
- Poisoning or suspected overdose
- Sudden severe headache
- Severe abdominal pain
- Severe injury or trauma

### Using QuickCare Safely

1. **Always seek professional medical advice** for diagnosis and treatment
2. **In emergencies, call emergency services immediately** - do not wait for app assessment
3. **Keep your symptoms description accurate** - provide detailed information
4. **Follow medical professional guidance over app recommendations**
5. **Report any critical symptoms** to emergency services directly

### Legal Notice

Users of QuickCare assume all responsibility for their healthcare decisions. The developers and maintainers of QuickCare are not liable for any adverse outcomes resulting from use of this application.

---

## Support & Contact

For issues, feature requests, or feedback:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review logs in `logs/quickcare.log`
3. Verify configuration in `.env` and `config.py`

---

## License & Attribution

- **Framework:** Flask (BSD License)
- **AI Service:** Google Generative AI (Gemini)
- **Dependencies:** See `requirements.txt`

---

## Version History

### v1.0.0 (Initial Release)
- Symptom urgency assessment
- Medical department finder
- First-aid guidance
- Decision support system
- File-based data persistence
- Comprehensive logging
- Web-based UI

---

## Getting Started Checklist

- [ ] Python 3.9+ installed
- [ ] Project folder extracted/cloned
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Google Gemini API key obtained
- [ ] `.env` file created and configured
- [ ] Application started (`python run.py`)
- [ ] Browser opened to `http://localhost:5000`
- [ ] Test assessment completed successfully
- [ ] Logs appear in `logs/quickcare.log`

---

## Quick Reference Commands

```bash
# Activate virtual environment
venv\Scripts\activate              # Windows
source venv/bin/activate           # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run application
python run.py

# View logs
type logs\quickcare.log            # Windows
cat logs/quickcare.log             # macOS/Linux

# Check Python version
python --version

# List installed packages
pip list

# Deactivate virtual environment
deactivate
```

---

**Happy exploring with QuickCare! Remember: Always consult healthcare professionals for medical advice.**
