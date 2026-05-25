# Ollama Setup Guide

## What is Ollama?

Ollama is a tool that lets you run large language models (like Mistral, Llama) on your own computer for free. No API costs!

## Installation

### Mac (Intel & Apple Silicon)

```bash
# Using Homebrew (easiest)
brew install ollama

# Or download directly
# https://ollama.ai
```

### Linux

```bash
# Download and run installer
curl https://ollama.ai/install.sh | sh

# Or using package manager (Ubuntu/Debian)
sudo apt-get install ollama
```

### Windows

1. Download from: https://ollama.ai
2. Run the installer
3. Open Command Prompt or PowerShell

## Start Ollama

```bash
# Start the Ollama server
ollama serve

# This will:
# - Start server on http://localhost:11434
# - Be ready to accept requests
# - Keep running (don't close this terminal)
```

You should see:
```
listening on 127.0.0.1:11434
```

## Download Model (One Time)

In a NEW terminal window:

```bash
# Download Mistral 7B model
# First time: ~4.5 GB download, takes 2-3 minutes
ollama pull mistral

# Verify it downloaded
ollama list
```

You should see:
```
NAME            ID              SIZE
mistral:latest  xyz123abc       4.2GB
```

## Test Ollama

```bash
# Simple test
ollama run mistral "Say hello in 5 words"

# API test
curl -X POST http://localhost:11434/api/generate \
  -d '{
    "model": "mistral",
    "prompt": "Explain simply: What is insurance?",
    "stream": false
  }'
```

## Performance Tips

### Slow Responses?

1. **Check RAM**: Ollama works best with 8GB+ RAM
   ```bash
   # Linux
   free -h
   
   # Mac
   memory_pressure
   
   # Windows
   Get-WmiObject -class "win32_physicalmemory"
   ```

2. **Close other apps**: Frees up memory

3. **Check GPU availability**:
   - Mac Silicon: Uses GPU automatically
   - Linux NVIDIA: Install CUDA drivers
   - Windows: Check in settings

### Storage Space

- Mistral 7B: ~4.5 GB
- Other models: 3-30 GB
- Make sure you have extra space for temp files

## Alternative Models

If Mistral is too slow, try smaller models:

```bash
# Faster, smaller models
ollama pull neural-chat    # 4.7 GB, faster
ollama pull orca-mini      # 1.3 GB, very fast

# Larger, better quality
ollama pull llama2         # 7B model
ollama pull mixtral        # More powerful
```

## Troubleshooting

### "Cannot connect to Ollama"

```bash
# Make sure server is running
ollama serve

# Check it's accessible
curl http://localhost:11434/api/tags

# Should show list of models
```

### "Model not found"

```bash
# Pull the model first
ollama pull mistral

# Verify
ollama list
```

### "Out of memory" errors

1. Close other apps
2. Try smaller model: `ollama pull orca-mini`
3. Reduce context window in prompts
4. Add RAM if possible

### Very slow responses (>30 sec)

1. Check available RAM: `free -h`
2. Try faster model
3. Reduce batch size
4. CPU might be too slow; consider upgrade

## Keep Updated

```bash
# Update Ollama
brew upgrade ollama    # Mac

# Update model
ollama pull mistral   # Gets latest version
```

## System Requirements (Recommended)

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| RAM | 4 GB | 8+ GB |
| Storage | 10 GB | 30+ GB |
| CPU | 2 cores | 4+ cores |
| GPU | Optional | Yes (much faster) |

## Running Ollama in Background

### Mac

```bash
# Start as service
brew services start ollama

# Stop service
brew services stop ollama

# Check status
brew services list
```

### Linux

```bash
# Start as service
sudo systemctl start ollama

# Enable on boot
sudo systemctl enable ollama

# Check status
sudo systemctl status ollama
```

### Windows

Ollama automatically starts as Windows service after installation.

```cmd
# Check if running
netstat -an | find "11434"
```

## Next Steps

1. ✅ Install Ollama
2. ✅ Download Mistral model
3. ✅ Verify it works
4. → [Set up LibreTranslate](./LIBRETRANSLATE_SETUP.md)
5. → [Deploy to Cloud](./CLOUD_RUN_SETUP.md)
