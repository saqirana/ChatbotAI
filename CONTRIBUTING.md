# Contributing to AI Chatbot API

Thank you for your interest in contributing to the AI Chatbot API! This document provides guidelines and instructions for contributing.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [Making Changes](#making-changes)
5. [Testing](#testing)
6. [Submitting Changes](#submitting-changes)
7. [Style Guidelines](#style-guidelines)

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to uphold this code. Please be respectful and constructive in your interactions.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally
3. **Create a branch** for your changes
4. **Make your changes** following our guidelines
5. **Test your changes** thoroughly
6. **Submit a pull request**

## Development Setup

### Prerequisites

- Python 3.9+
- Git
- Virtual environment tool

### Setup Steps

```bash
# Clone your fork
git clone https://github.com/yourusername/ChatbotAI.git
cd ChatbotAI

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install black flake8 mypy pytest pytest-asyncio pytest-cov

# Copy environment template
cp .env.example .env
```

## Making Changes

### Branch Naming

Use descriptive branch names:
- `feature/add-streaming-support`
- `bugfix/fix-token-counting`
- `docs/improve-api-examples`
- `refactor/optimize-response-generation`

### Commit Messages

Write clear, concise commit messages:

```
feat: Add streaming response support

- Implement SSE endpoint for streaming
- Add stream parameter to ChatRequest
- Update documentation

Closes #123
```

Format:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `test:` - Test updates
- `chore:` - Maintenance tasks

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest test_api.py

# Run specific test
pytest test_api.py::TestChatEndpoint::test_chat_basic
```

### Writing Tests

- Write tests for all new features
- Maintain or improve code coverage
- Use descriptive test names
- Follow the existing test structure

Example:

```python
class TestNewFeature:
    """Test new feature"""
    
    def test_feature_works(self, client):
        """Test that feature works correctly"""
        response = client.post("/endpoint", json={"data": "test"})
        assert response.status_code == 200
        assert "expected_field" in response.json()
```

## Submitting Changes

### Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new features
3. **Run all tests** and ensure they pass
4. **Update CHANGELOG.md** with your changes
5. **Create pull request** with clear description

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] All tests pass
- [ ] Added new tests
- [ ] Manual testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] No new warnings
- [ ] Changelog updated
```

## Style Guidelines

### Python Code Style

Follow PEP 8 with these specifics:

```python
# Good: Type hints
def process_message(message: str, temperature: float = 0.7) -> dict:
    """Process message with AI model"""
    pass

# Good: Docstrings
def chat(request: ChatRequest) -> ChatResponse:
    """
    Process chat request and return AI response.
    
    Args:
        request: ChatRequest containing message and parameters
        
    Returns:
        ChatResponse with AI-generated message
        
    Raises:
        HTTPException: If processing fails
    """
    pass

# Good: Clear variable names
conversation_history = []
max_token_limit = 1000

# Bad: Unclear names
ch = []
mtl = 1000
```

### Code Formatting

Use `black` for formatting:

```bash
# Format all Python files
black .

# Check formatting
black --check .
```

### Type Checking

Use `mypy` for type checking:

```bash
# Run type checker
mypy app/

# Strict mode
mypy --strict app/
```

### Linting

Use `flake8` for linting:

```bash
# Run linter
flake8 app/

# With specific rules
flake8 --max-line-length=100 --extend-ignore=E203,W503 app/
```

## Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Use Google-style docstrings
- Include type hints
- Document exceptions

### API Documentation

- Update OpenAPI schema if endpoints change
- Add examples for new features
- Update README.md

### User Documentation

- Update EXAMPLES.md with usage examples
- Add tutorials for complex features
- Keep documentation in sync with code

## Feature Requests

To request a feature:

1. **Check existing issues** to avoid duplicates
2. **Create an issue** with:
   - Clear title
   - Detailed description
   - Use cases
   - Proposed implementation (optional)
3. **Wait for discussion** before implementing

## Bug Reports

To report a bug:

1. **Check existing issues** first
2. **Create an issue** with:
   - Clear title
   - Steps to reproduce
   - Expected behavior
   - Actual behavior
   - Environment details
   - Error messages/logs
3. **Use bug report template**

## Questions?

- Check [README.md](README.md) for general info
- Search [existing issues](https://github.com/yourusername/ChatbotAI/issues)
- Create a new issue with question label
- Email: saqi_rana@hotmail.com

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to AI Chatbot API! 🚀

