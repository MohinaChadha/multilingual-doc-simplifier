# LibreTranslate Setup Guide

## What is LibreTranslate?

LibreTranslate is an open-source translation service. Unlike Google Translate API, it runs on your machine with no API costs!

Supports: Hindi, Marathi, Spanish, and 100+ other languages.

## Installation

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- 2 GB RAM minimum

### Option 1: Using Docker (Recommended)

Docker bundles everything - easiest installation.

```bash
# 1. Install Docker from: https://docker.com

# 2. Run LibreTranslate
docker run -d \
  -p 5000:5000 \
  --name libretranslate \
  libretranslate/libretranslate

# 3. Check it's running
curl http://localhost:5000/frontend/settings
```

### Option 2: Using Python

```bash
# 1. Install LibreTranslate
pip install libretranslate

# 2. Install additional language models
# This is required for Hindi/Marathi support
pip install argostranslate
python -m argostranslate

# 3. Start server
libretranslate --host 0.0.0.0 --port 5000

# Server starts on http://localhost:5000
```

### Option 3: From Source

```bash
# For developers who want latest features
git clone https://github.com/LibreTranslate/LibreTranslate.git
cd LibreTranslate

pip install -r requirements.txt
python -m libretranslate.main --host 0.0.0.0 --port 5000
```

## Verify Installation

```bash
# Test the server
curl http://localhost:5000/frontend/settings

# Should return JSON with language info
```

## Download Language Models

LibreTranslate uses Argos Translate models. Download them once:

```bash
# Python method
python

>>> import argostranslate.package
>>> from argostranslate import package

# Download English to Hindi
>>> package.install("en", "hi")

# Download English to Marathi  
>>> package.install("en", "mr")

# Download English to Spanish
>>> package.install("en", "es")

# Exit
>>> exit()
```

Or automated:

```bash
python -c "
import argostranslate.package
from argostranslate import package
for lang in ['hi', 'mr', 'es']:
    package.install('en', lang)
"
```

## Test Translation

```bash
# Test API
curl -X POST http://localhost:5000/translate \
  -H "Content-Type: application/json" \
  -d '{
    "q": "You must show your health card",
    "source_language": "en",
    "target_language": "hi"
  }'

# Should return:
# {"translatedText": "आपको अपना स्वास्थ्य कार्ड दिखाना होगा"}
```

## Language Codes

| Language | Code |
|----------|------|
| English | en |
| Hindi | hi |
| Marathi | mr |
| Spanish | es |
| French | fr |
| German | de |
| Chinese | zh |

## Configuration

### Start with Custom Settings

```bash
# Specify host and port
libretranslate \
  --host 0.0.0.0 \
  --port 5000 \
  --load-only en,hi,mr,es

# Only load languages you need (saves RAM)
```

### Environment Variables

```bash
# Set in terminal before starting
export LT_HOST=0.0.0.0
export LT_PORT=5000
export LT_LOAD_ONLY=en,hi,mr,es

libretranslate
```

## Performance Tips

### High Memory Usage?

```bash
# Only load needed languages (saves 1-2 GB)
libretranslate --load-only en,hi,mr,es

# Reduce concurrent requests
libretranslate --req-limit 10
```

### Slow Translations?

1. Check available RAM: `free -h`
2. Ensure models are fully loaded
3. Don't use too many languages simultaneously
4. Consider GPU support (advanced)

### Storage

- Base installation: ~300 MB
- Each language model: 100-500 MB
- For en→hi,mr,es: ~1.5 GB total

## Running as Background Service

### Mac/Linux with systemd

Create file: `/etc/systemd/system/libretranslate.service`

```ini
[Unit]
Description=LibreTranslate Service
After=network.target

[Service]
Type=simple
User=YOUR_USERNAME
ExecStart=/usr/local/bin/libretranslate --host 0.0.0.0 --port 5000
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Then:

```bash
sudo systemctl daemon-reload
sudo systemctl start libretranslate
sudo systemctl enable libretranslate  # Start on boot
```

### Mac with Homebrew

```bash
brew services start libretranslate
brew services stop libretranslate
```

### Docker (Background)

```bash
# Already running in background if started with -d
docker ps | grep libretranslate

# Stop
docker stop libretranslate

# Restart
docker start libretranslate
```

## Docker with Language Persistence

Models are downloaded inside container. To persist:

```bash
# Create volume
docker volume create libretranslate-data

# Run with volume
docker run -d \
  -p 5000:5000 \
  -v libretranslate-data:/home/user/.local/share/argostranslate \
  --name libretranslate \
  libretranslate/libretranslate
```

## Troubleshooting

### "Cannot connect to LibreTranslate"

```bash
# Make sure it's running
libretranslate --host 0.0.0.0 --port 5000

# Test connection
curl http://localhost:5000/frontend/settings
```

### "Language not available"

```bash
# Download the language
python -c "
import argostranslate.package
from argostranslate import package
package.install('en', 'hi')  # Hindi
package.install('en', 'mr')  # Marathi
package.install('en', 'es')  # Spanish
"
```

### "Out of memory"

```bash
# Load only needed languages
libretranslate --load-only en,hi,mr,es

# Or use Docker with memory limit
docker run -d \
  -p 5000:5000 \
  -m 2g \
  libretranslate/libretranslate
```

### Poor translation quality

1. Verify language models are downloaded
2. Check translation is en→target (not en→en)
3. Try with simpler text first
4. Note: Open-source models less accurate than commercial APIs

## Next Steps

1. ✅ Install LibreTranslate
2. ✅ Download language models
3. ✅ Verify it works
4. → [Set up Ollama](./OLLAMA_SETUP.md) (if not done)
5. → [Run Streamlit App](#run-the-web-app)
6. → [Deploy to Cloud](./CLOUD_RUN_SETUP.md)

## Run the Web App

Once both Ollama and LibreTranslate are running:

```bash
# Terminal 3: Run the Streamlit app
streamlit run streamlit_app.py

# Opens on http://localhost:8501
```
