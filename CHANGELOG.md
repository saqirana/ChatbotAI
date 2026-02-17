# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-17

### Added
- Initial release of AI Chatbot API
- Support for OpenAI GPT models (GPT-3.5, GPT-4, GPT-4 Turbo)
- Support for Anthropic Claude models (Opus, Sonnet, Haiku)
- RESTful API with FastAPI framework
- Conversation management with history tracking
- Configurable chat parameters (temperature, max_tokens)
- Health check and monitoring endpoints
- Auto-generated API documentation (Swagger UI & ReDoc)
- Environment-based configuration
- Comprehensive error handling and logging
- CORS support for cross-origin requests
- Demo mode for testing without API keys
- Docker support with Dockerfile and docker-compose
- Comprehensive test suite with pytest
- Professional documentation (README, EXAMPLES, CONTRIBUTING)
- MIT License

### Features
- `/api/v1/chat` - Send chat messages and receive AI responses
- `/api/v1/models` - Get list of available AI models
- `/api/v1/conversations` - Create and manage conversations
- `/health` - Health check endpoint
- `/docs` - Interactive API documentation

### Technical
- Type-safe implementation with Pydantic models
- Async/await for concurrent request handling
- Graceful fallback to demo mode
- Token usage tracking
- Rate limiting ready
- Production-ready logging

