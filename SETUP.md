# QuickCare - Setup Instructions

## Project Location
📁 **C:\Users\nikhi\quickcare**

## What's Been Created

### ✅ Core Application Files
- `run.py` - Application entry point
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies
- `.env.example` - Environment template
- `.gitignore` - Git ignore file

### ✅ Application Modules (app/)
- `__init__.py` - Flask app factory & logging
- `main.py` - Flask routes and endpoints
- `ai_engine.py` - Google Gemini API integration
- `healthcare_logic.py` - Core assessment logic
- `data_handler.py` - JSON file I/O

### ✅ Frontend Templates (app/templates/)
- `index.html` - Home page
- `symptom_checker.html` - Assessment form
- `results.html` - Results display
- `about.html` - About page
- `error.html` - Error handling

### ✅ Data Directories
- `data/` - Will store JSON files
- `logs/` - Will store application logs
- `venv/` - Virtual environment

### ✅ Documentation
- `README.md` - Comprehensive guide (100+ sections)

## Next Steps: Setup & Configuration

### 1. Get Google Gemini API Key
**IMPORTANT**: You need an API key to use Gemini
1. Go to: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key

### 2. Create .env File
```bash
cd C:\Users\nikhi\quickcare
copy .env.example .env
```

**Edit .env file** and add your API key:
```
GEMINI_API_KEY=your_api_key_here
FLASK_ENV=development
FLASK_DEBUG=True
LOG_LEVEL=INFO
```

### 3. Verify Installation
```bash
cd C:\Users\nikhi\quickcare
venv\Scripts\python -c "import flask; print('Flask is installed!')"
```

### 4. Run the Application
```bash
cd C:\Users\nikhi\quickcare
python run.py
```

**Expected output**:
```
QuickCare Application Starting
============================================================
Access the application at: http://localhost:5000
Press CTRL+C to stop the server
============================================================
```

### 5. Open in Browser
Navigate to: **http://localhost:5000**

## Virtual Environment Info
- **Location**: `C:\Users\nikhi\quickcare\venv`
- **Activate**: `venv\Scripts\activate`
- **Deactivate**: `deactivate`
- **Python Version**: 3.11.9
- **Pip Version**: 26.1.1

## Dependencies Installed
✓ Flask 3.1.3
✓ google-generativeai 0.8.6
✓ Flask-Cors 6.0.2
✓ python-dotenv 1.0.0
✓ All supporting libraries

## Project Structure
```
quickcare/
├── venv/                          # ✓ Virtual environment
├── app/
│   ├── __init__.py                # ✓ App factory
│   ├── main.py                    # ✓ Routes
│   ├── ai_engine.py               # ✓ Gemini integration
│   ├── healthcare_logic.py        # ✓ Assessment logic
│   ├── data_handler.py            # ✓ File I/O
│   └── templates/
│       ├── index.html             # ✓ Home
│       ├── symptom_checker.html   # ✓ Form
│       ├── results.html           # ✓ Results
│       ├── about.html             # ✓ About
│       └── error.html             # ✓ Error pages
├── data/                          # ✓ Data directory
├── logs/                          # ✓ Logs directory
├── config.py                      # ✓ Config
├── run.py                         # ✓ Entry point
├── requirements.txt               # ✓ Dependencies
├── .env.example                   # ✓ Env template
├── .env                           # ⏳ Create this
├── .gitignore                     # ✓ Git ignore
└── README.md                      # ✓ Documentation

## Important Notes

1. **API Key Required**: App won't work without Gemini API key in .env
2. **Internet Required**: Needs connection to Google Gemini API
3. **Port 5000**: Default port (can be changed in run.py)
4. **Data Files**: Auto-created on first run
5. **Logs**: Saved to `logs/quickcare.log`

## Troubleshooting

**Import errors?**
```bash
cd C:\Users\nikhi\quickcare
venv\Scripts\pip list  # Check what's installed
```

**API key error?**
- Check .env file exists
- Verify API key is set correctly (no quotes)
- Restart the application

**Port in use?**
Edit `run.py`, change `port=5000` to `port=5001`

## Quick Reference Commands

```bash
# Activate venv
cd C:\Users\nikhi\quickcare
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run app
python run.py

# View logs
type logs\quickcare.log

# Deactivate venv
deactivate
```

## Support & Documentation
See **README.md** for comprehensive documentation including:
- Feature explanations
- API documentation
- Logging setup
- Troubleshooting guide
- Security & disclaimer information
- Future enhancements

---

**Status**: ✅ Project created and ready for configuration
**Next Action**: Add GEMINI_API_KEY to .env file and run `python run.py`
