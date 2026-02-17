"""
Unit tests for the AI Chatbot API
"""

import pytest
from fastapi.testclient import TestClient
from datetime import datetime

from main import app
from app.models import Message, MessageRole, ChatRequest
from app.chatbot import ChatbotService
from app.config import Settings


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


@pytest.fixture
def settings():
    """Create test settings"""
    return Settings()


@pytest.fixture
def chatbot_service(settings):
    """Create chatbot service"""
    return ChatbotService(settings)


class TestRootEndpoints:
    """Test root endpoints"""

    def test_root(self, client):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "AI Chatbot API"
        assert data["version"] == "1.0.0"
        assert data["status"] == "operational"

    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data


class TestChatEndpoint:
    """Test chat endpoints"""

    def test_chat_basic(self, client):
        """Test basic chat request"""
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "Hello"
                }
            ]
        }
        response = client.post("/api/v1/chat", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert data["message"]["role"] == "assistant"
        assert "content" in data["message"]

    def test_chat_with_model(self, client):
        """Test chat with specific model"""
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "What is AI?"
                }
            ],
            "model": "gpt-3.5-turbo"
        }
        response = client.post("/api/v1/chat", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "model" in data

    def test_chat_with_parameters(self, client):
        """Test chat with custom parameters"""
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "Tell me a joke"
                }
            ],
            "temperature": 0.9,
            "max_tokens": 100
        }
        response = client.post("/api/v1/chat", json=payload)
        assert response.status_code == 200

    def test_chat_multi_turn(self, client):
        """Test multi-turn conversation"""
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "My name is Alice"
                },
                {
                    "role": "assistant",
                    "content": "Hello Alice!"
                },
                {
                    "role": "user",
                    "content": "What is my name?"
                }
            ]
        }
        response = client.post("/api/v1/chat", json=payload)
        assert response.status_code == 200

    def test_chat_invalid_request(self, client):
        """Test chat with invalid request"""
        payload = {
            "messages": []
        }
        response = client.post("/api/v1/chat", json=payload)
        # Should handle empty messages gracefully


class TestModelsEndpoint:
    """Test models endpoint"""

    def test_get_models(self, client):
        """Test get available models"""
        response = client.get("/api/v1/models")
        assert response.status_code == 200
        data = response.json()
        assert "models" in data
        assert "default_model" in data
        assert isinstance(data["models"], list)


class TestConversationEndpoints:
    """Test conversation management endpoints"""

    def test_create_conversation(self, client):
        """Test create conversation"""
        response = client.post("/api/v1/conversations")
        assert response.status_code == 200
        data = response.json()
        assert "conversation_id" in data
        assert "created_at" in data

    def test_get_conversation(self, client):
        """Test get conversation history"""
        # Create conversation first
        create_response = client.post("/api/v1/conversations")
        conversation_id = create_response.json()["conversation_id"]

        # Get conversation
        response = client.get(f"/api/v1/conversations/{conversation_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["conversation_id"] == conversation_id
        assert "messages" in data

    def test_get_nonexistent_conversation(self, client):
        """Test get nonexistent conversation"""
        response = client.get("/api/v1/conversations/invalid_id")
        assert response.status_code == 404


class TestChatbotService:
    """Test chatbot service"""

    @pytest.mark.asyncio
    async def test_generate_mock_response(self, chatbot_service):
        """Test mock response generation"""
        messages = [
            Message(role=MessageRole.USER, content="Hello")
        ]
        response = await chatbot_service.generate_response(messages)
        assert response.message.role == MessageRole.ASSISTANT
        assert len(response.message.content) > 0

    def test_get_available_models(self, chatbot_service):
        """Test get available models"""
        models = chatbot_service.get_available_models()
        assert isinstance(models, list)
        assert len(models) > 0

    def test_create_conversation(self, chatbot_service):
        """Test create conversation"""
        conversation_id = chatbot_service.create_conversation()
        assert conversation_id.startswith("conv_")
        assert len(conversation_id) > 5

    def test_get_conversation_history(self, chatbot_service):
        """Test get conversation history"""
        conversation_id = chatbot_service.create_conversation()
        history = chatbot_service.get_conversation_history(conversation_id)
        assert history.conversation_id == conversation_id
        assert isinstance(history.messages, list)

    def test_get_nonexistent_conversation(self, chatbot_service):
        """Test get nonexistent conversation"""
        with pytest.raises(ValueError):
            chatbot_service.get_conversation_history("invalid_id")


class TestModels:
    """Test Pydantic models"""

    def test_message_model(self):
        """Test Message model"""
        message = Message(
            role=MessageRole.USER,
            content="Test message"
        )
        assert message.role == MessageRole.USER
        assert message.content == "Test message"
        assert isinstance(message.timestamp, datetime)

    def test_chat_request_model(self):
        """Test ChatRequest model"""
        request = ChatRequest(
            messages=[
                Message(role=MessageRole.USER, content="Hello")
            ]
        )
        assert len(request.messages) == 1
        assert request.model == "gpt-3.5-turbo"
        assert request.temperature == 0.7

    def test_chat_request_validation(self):
        """Test ChatRequest validation"""
        # Temperature out of range
        with pytest.raises(ValueError):
            ChatRequest(
                messages=[Message(role=MessageRole.USER, content="Hi")],
                temperature=3.0
            )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

