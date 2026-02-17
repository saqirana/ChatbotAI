# Quick Start Guide

Get your AI Chatbot API up and running in minutes!

## 🚀 Quick Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ChatbotAI.git
cd ChatbotAI
```

### 2. Set Up Virtual Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate it
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API keys (optional for demo mode)
nano .env  # or use your preferred editor
```

### 5. Run the Application

```bash
# Start the server
python main.py

# Or use uvicorn directly
uvicorn main:app --reload
```

The API will be available at: **http://localhost:8000**

### 6. Test the API

Open your browser and visit:
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

Or use curl:
```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Hello!"}
    ]
  }'
```

## 🐳 Docker Quick Start

### Using Docker Compose (Recommended)

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Using Docker

```bash
# Build image
docker build -t chatbot-api .

# Run container
docker run -p 8000:8000 --env-file .env chatbot-api
```

## 📝 Configuration

### Environment Variables

Edit `.env` file:

```env
# Required for full functionality (optional for demo)
OPENAI_API_KEY=sk-your-openai-key-here
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here

# Optional settings
DEFAULT_MODEL=gpt-3.5-turbo
DEFAULT_TEMPERATURE=0.7
DEFAULT_MAX_TOKENS=1000
DEBUG=False
```

### Getting API Keys

#### OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new API key
4. Copy it to your `.env` file

#### Anthropic API Key
1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to API Keys
4. Create a new key
5. Copy it to your `.env` file

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# View coverage report
open htmlcov/index.html  # Mac
xdg-open htmlcov/index.html  # Linux
start htmlcov\index.html  # Windows
```

## 💡 First API Call

### Python Example

```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/chat",
    json={
        "messages": [
            {"role": "user", "content": "What is AI?"}
        ]
    }
)

print(response.json()["message"]["content"])
```

### JavaScript Example

```javascript
fetch('http://localhost:8000/api/v1/chat', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    messages: [
      {role: 'user', content: 'What is AI?'}
    ]
  })
})
.then(res => res.json())
.then(data => console.log(data.message.content));
```

## 📚 Next Steps

1. **Read the Documentation**: Check out [README.md](README.md) for detailed info
2. **Explore Examples**: See [EXAMPLES.md](EXAMPLES.md) for more usage examples
3. **API Documentation**: Visit http://localhost:8000/docs for interactive API docs
4. **Customize**: Modify settings in `.env` to fit your needs
5. **Contribute**: See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

## 🆘 Troubleshooting

### Port 8000 Already in Use
```bash
# Use a different port
uvicorn main:app --port 8001
```

### Module Not Found Errors
```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # Linux/Mac

# Reinstall dependencies
pip install -r requirements.txt
```

### API Key Issues
- Demo mode works without API keys
- Verify `.env` file exists and has correct keys
- Check for typos in API keys
- Ensure no quotes around keys in `.env`

### Docker Issues
```bash
# Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up
```

## 📞 Need Help?

- **Documentation**: [README.md](README.md)
- **Examples**: [EXAMPLES.md](EXAMPLES.md)
- **Issues**: Create an issue on GitHub
- **Email**: saqi_rana@hotmail.com

---

**Ready to build something amazing? Let's go! 🚀**

