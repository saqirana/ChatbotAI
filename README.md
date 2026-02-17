# 🤖 AI Chatbot API

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green)
![License](https://img.shields.io/badge/license-MIT-blue)
![Status](https://img.shields.io/badge/status-active-success)

**A professional, production-ready AI chatbot API built with FastAPI**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [API Documentation](#-api-documentation) • [Contributing](#-contributing)

</div>

---

## 📋 Overview

This is a sophisticated AI-powered chatbot API that provides seamless integration with multiple AI providers including OpenAI (GPT models) and Anthropic (Claude models). Built with modern Python technologies and best practices, it's designed for scalability, reliability, and ease of use.

### 🎯 Key Highlights

- **Multi-Provider Support**: Seamlessly switch between OpenAI and Anthropic models
- **RESTful API**: Clean, well-documented REST endpoints
- **Conversation Management**: Track and manage conversation histories
- **Production Ready**: Comprehensive error handling, logging, and validation
- **Developer Friendly**: Auto-generated API documentation with Swagger UI
- **Type Safe**: Full type hints and Pydantic models for data validation
- **Flexible Configuration**: Environment-based configuration management

## ✨ Features

### Core Capabilities

- 🧠 **Multiple AI Models**: Support for GPT-3.5, GPT-4, Claude 3 (Opus, Sonnet, Haiku)
- 💬 **Conversation Tracking**: Create and manage multi-turn conversations
- 🎛️ **Customizable Parameters**: Control temperature, max tokens, and model selection
- 📊 **Usage Tracking**: Monitor token usage and API costs
- 🔒 **Security**: Environment-based API key management
- 🚀 **High Performance**: Async/await for concurrent request handling
- 📝 **Comprehensive Logging**: Detailed logging for debugging and monitoring
- 🌐 **CORS Support**: Configurable cross-origin resource sharing
- 📖 **Auto Documentation**: Interactive API docs at `/docs`

### Technical Features

- **FastAPI Framework**: Modern, fast web framework for building APIs
- **Pydantic Validation**: Automatic request/response validation
- **Type Hints**: Full type safety throughout the codebase
- **Error Handling**: Graceful error handling with meaningful messages
- **Demo Mode**: Works without API keys for testing and development

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/ChatbotAI.git
cd ChatbotAI
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Linux/Mac:
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API keys
# OPENAI_API_KEY=your_openai_api_key_here
# ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### Step 5: Run the Application

```bash
# Development mode with auto-reload
python main.py

# Or using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

## 📚 Usage

### Quick Start Example

```python
import requests

# Send a chat message
response = requests.post(
    "http://localhost:8000/api/v1/chat",
    json={
        "messages": [
            {
                "role": "user",
                "content": "What is artificial intelligence?"
            }
        ],
        "model": "gpt-3.5-turbo",
        "temperature": 0.7,
        "max_tokens": 1000
    }
)

print(response.json())
```

### Using cURL

```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Hello, how are you?"
      }
    ],
    "model": "gpt-3.5-turbo"
  }'
```

### Managing Conversations

```python
import requests

# Create a new conversation
conv_response = requests.post("http://localhost:8000/api/v1/conversations")
conversation_id = conv_response.json()["conversation_id"]

# Get conversation history
history = requests.get(f"http://localhost:8000/api/v1/conversations/{conversation_id}")
print(history.json())
```

## 🔌 API Documentation

### Endpoints

#### `GET /`
Root endpoint with API information

**Response:**
```json
{
  "name": "AI Chatbot API",
  "version": "1.0.0",
  "status": "operational",
  "timestamp": "2024-01-01T12:00:00",
  "endpoints": {
    "chat": "/api/v1/chat",
    "health": "/health",
    "docs": "/docs"
  }
}
```

#### `GET /health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "service": "AI Chatbot API"
}
```

#### `POST /api/v1/chat`
Send a chat message and receive AI response

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Your message here"
    }
  ],
  "model": "gpt-3.5-turbo",
  "temperature": 0.7,
  "max_tokens": 1000
}
```

**Response:**
```json
{
  "message": {
    "role": "assistant",
    "content": "AI response here",
    "timestamp": "2024-01-01T12:00:01"
  },
  "model": "gpt-3.5-turbo",
  "usage": {
    "prompt_tokens": 10,
    "completion_tokens": 50,
    "total_tokens": 60
  },
  "timestamp": "2024-01-01T12:00:01"
}
```

#### `GET /api/v1/models`
Get list of available AI models

**Response:**
```json
{
  "models": [
    "gpt-3.5-turbo",
    "gpt-4",
    "claude-3-sonnet-20240229"
  ],
  "default_model": "gpt-3.5-turbo"
}
```

#### `POST /api/v1/conversations`
Create a new conversation

**Response:**
```json
{
  "conversation_id": "conv_123456789abc",
  "created_at": "2024-01-01T12:00:00"
}
```

#### `GET /api/v1/conversations/{conversation_id}`
Get conversation history

**Response:**
```json
{
  "conversation_id": "conv_123456789abc",
  "messages": [],
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:00"
}
```

### Interactive Documentation

Visit these URLs when the server is running:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🏗️ Project Structure

```
ChatbotAI/
├── app/
│   ├── __init__.py          # Package initialization
│   ├── chatbot.py           # Core chatbot service logic
│   ├── config.py            # Configuration management
│   └── models.py            # Pydantic data models
├── main.py                  # FastAPI application entry point
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `OPENAI_API_KEY` | OpenAI API key | None | No* |
| `ANTHROPIC_API_KEY` | Anthropic API key | None | No* |
| `DEFAULT_MODEL` | Default AI model | gpt-3.5-turbo | No |
| `DEFAULT_TEMPERATURE` | Default temperature | 0.7 | No |
| `DEFAULT_MAX_TOKENS` | Default max tokens | 1000 | No |
| `DEBUG` | Debug mode | False | No |
| `ALLOWED_ORIGINS` | CORS allowed origins | * | No |

*At least one API key is recommended for full functionality. The app works in demo mode without API keys.

### Model Options

#### OpenAI Models
- `gpt-3.5-turbo` - Fast and cost-effective
- `gpt-4` - Most capable model
- `gpt-4-turbo` - Enhanced GPT-4 with better performance

#### Anthropic Models
- `claude-3-opus-20240229` - Most capable Claude model
- `claude-3-sonnet-20240229` - Balanced performance
- `claude-3-haiku-20240307` - Fast and efficient

## 🧪 Testing

```bash
# Install development dependencies
pip install pytest pytest-asyncio pytest-cov

# Run tests
pytest

# Run tests with coverage
pytest --cov=app --cov-report=html
```

## 🚢 Deployment

### Docker Deployment (Coming Soon)

```bash
# Build Docker image
docker build -t chatbot-api .

# Run container
docker run -p 8000:8000 --env-file .env chatbot-api
```

### Production Considerations

1. **Security**: Use HTTPS in production
2. **API Keys**: Store securely using secrets management
3. **Rate Limiting**: Implement rate limiting for API endpoints
4. **Monitoring**: Set up logging and monitoring solutions
5. **Scaling**: Use load balancers for horizontal scaling

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit your changes**: `git commit -m 'Add amazing feature'`
4. **Push to the branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 style guidelines
- Add type hints to all functions
- Write unit tests for new features
- Update documentation as needed
- Keep commits atomic and well-described

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Saqib Rana**
- Email: saqi_rana@hotmail.com
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [OpenAI](https://openai.com/) - GPT models
- [Anthropic](https://www.anthropic.com/) - Claude models
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation

## 📞 Support

If you have any questions or need help, please:

1. Check the [documentation](#-api-documentation)
2. Search [existing issues](https://github.com/yourusername/ChatbotAI/issues)
3. Create a [new issue](https://github.com/yourusername/ChatbotAI/issues/new)
4. Email: saqi_rana@hotmail.com

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

Made with ❤️ by Muhammad Saqib

</div>


