# Podcast Sentiment Analysis Project

This project analyzes podcast transcripts for financial sentiment and generates predictions using OpenAI's GPT models.

## Setup

### 1. Virtual Environment
The project uses a Python virtual environment for dependency management:

```bash
# Activate the virtual environment
source .venv/bin/activate

# Or on Windows
.venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Run the setup script to create your environment files:

```bash
python setup.py
```

This will create:
- `.env` - Your actual API keys (DO NOT commit to git)
- `.env.example` - Template file for reference

**Important**: Update the `.env` file with your actual API keys:

```bash
# Edit .env file
OPENAI_API_KEY=your_actual_openai_api_key_here
CHATGPT_KEY=your_actual_openai_api_key_here
```

### 4. Configuration
The project includes a `config.py` file that handles:
- Loading environment variables from `.env` file
- Setting up OpenAI client
- Backward compatibility with different OpenAI library versions

## Usage

### Starting Jupyter Notebook
```bash
# Make sure virtual environment is activated
source .venv/bin/activate

# Start Jupyter
jupyter notebook
```

### Notebooks
- `podcast_predict.ipynb` - Main financial sentiment analysis
- `spotify_podcast_sentiment.ipynb` - Podcast processing and sentiment analysis
- `podcast_predict copy.ipynb` - Contact extraction analysis

### API Keys
All notebooks now automatically load API keys from environment variables. No more hardcoded keys!

## Dependencies

Key libraries included:
- `openai` - OpenAI API client
- `torch` - PyTorch for machine learning
- `transformers` - Hugging Face transformers
- `pandas` - Data manipulation
- `yfinance` - Yahoo Finance data
- `whisper` - Audio transcription
- `yt-dlp` - YouTube downloading
- `scikit-learn` - Machine learning utilities

## Security

- API keys are stored in `.env` file (git-ignored)
- Environment variables are loaded via `python-dotenv`
- No hardcoded credentials in code

## Project Structure

```
podcast_chatgpt/
├── .venv/                      # Virtual environment
├── .env                        # API keys (git-ignored)
├── .env.example               # Template for API keys
├── config.py                  # Configuration and environment loading
├── setup.py                   # Setup script
├── requirements.txt           # Python dependencies
├── podcast_predict.ipynb      # Main analysis notebook
├── spotify_podcast_sentiment.ipynb # Podcast processing
├── podcast_predict copy.ipynb # Contact extraction
└── testing/                   # Test files
```