"""
Chatbot service implementation with support for multiple AI providers
"""

from typing import List, Optional, Dict, Any
import openai
import anthropic
from datetime import datetime
import logging
import uuid

from app.models import Message, ChatResponse, MessageRole, ConversationHistory
from app.config import Settings

logger = logging.getLogger(__name__)


class ChatbotService:
    """Chatbot service for handling AI interactions"""

    def __init__(self, settings: Settings):
        """Initialize chatbot service"""
        self.settings = settings
        self.conversations: Dict[str, ConversationHistory] = {}

        # Initialize OpenAI client if API key is available
        if openai and settings.OPENAI_API_KEY:
            openai.api_key = settings.OPENAI_API_KEY
            self.openai_available = True
            logger.info("OpenAI client initialized")
        else:
            self.openai_available = False
            if not openai:
                logger.warning("OpenAI package not installed")
            else:
                logger.warning("OpenAI API key not found")

        # Initialize Anthropic client if API key is available
        if anthropic and settings.ANTHROPIC_API_KEY:
            self.anthropic_client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
            self.anthropic_available = True
            logger.info("Anthropic client initialized")
        else:
            self.anthropic_available = False
            if not anthropic:
                logger.warning("Anthropic package not installed")
            else:
                logger.warning("Anthropic API key not found")

    async def generate_response(
        self,
        messages: List[Message],
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ) -> ChatResponse:
        """
        Generate AI response based on conversation messages

        Args:
            messages: List of conversation messages
            model: AI model to use
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response

        Returns:
            ChatResponse with AI-generated message
        """
        model = model or self.settings.DEFAULT_MODEL
        temperature = temperature or self.settings.DEFAULT_TEMPERATURE
        max_tokens = max_tokens or self.settings.DEFAULT_MAX_TOKENS

        # Determine which provider to use based on model
        if model.startswith("gpt") or model.startswith("text-"):
            return await self._generate_openai_response(messages, model, temperature, max_tokens)
        elif model.startswith("claude"):
            return await self._generate_anthropic_response(messages, model, temperature, max_tokens)
        else:
            # Default to mock response for demo purposes
            return await self._generate_mock_response(messages, model, temperature, max_tokens)

    async def _generate_openai_response(
        self,
        messages: List[Message],
        model: str,
        temperature: float,
        max_tokens: int
    ) -> ChatResponse:
        """Generate response using OpenAI API"""
        if not self.openai_available:
            return await self._generate_mock_response(messages, model, temperature, max_tokens)

        try:
            # Convert messages to OpenAI format
            openai_messages = [
                {"role": msg.role.value, "content": msg.content}
                for msg in messages
            ]

            # Call OpenAI API
            response = await openai.ChatCompletion.acreate(
                model=model,
                messages=openai_messages,
                temperature=temperature,
                max_tokens=max_tokens
            )

            # Extract response
            assistant_message = Message(
                role=MessageRole.ASSISTANT,
                content=response.choices[0].message.content,
                timestamp=datetime.now(timezone.utc)
            )

            usage = {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }

            return ChatResponse(
                message=assistant_message,
                model=model,
                usage=usage,
                timestamp=datetime.now(timezone.utc)
            )

        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            # Fallback to mock response
            return await self._generate_mock_response(messages, model, temperature, max_tokens)

    async def _generate_anthropic_response(
        self,
        messages: List[Message],
        model: str,
        temperature: float,
        max_tokens: int
    ) -> ChatResponse:
        """Generate response using Anthropic API"""
        if not self.anthropic_available:
            return await self._generate_mock_response(messages, model, temperature, max_tokens)

        try:
            # Convert messages to Anthropic format
            anthropic_messages = [
                {"role": msg.role.value, "content": msg.content}
                for msg in messages
                if msg.role != MessageRole.SYSTEM
            ]

            # Extract system message if present
            system_message = next(
                (msg.content for msg in messages if msg.role == MessageRole.SYSTEM),
                None
            )

            # Call Anthropic API
            response = self.anthropic_client.messages.create(
                model=model,
                messages=anthropic_messages,
                system=system_message,
                temperature=temperature,
                max_tokens=max_tokens
            )

            # Extract response
            assistant_message = Message(
                role=MessageRole.ASSISTANT,
                content=response.content[0].text,
                timestamp=datetime.now(timezone.utc)
            )

            usage = {
                "prompt_tokens": response.usage.input_tokens,
                "completion_tokens": response.usage.output_tokens,
                "total_tokens": response.usage.input_tokens + response.usage.output_tokens
            }

            return ChatResponse(
                message=assistant_message,
                model=model,
                usage=usage,
                timestamp=datetime.now(timezone.utc)
            )

        except Exception as e:
            logger.error(f"Anthropic API error: {str(e)}")
            # Fallback to mock response
            return await self._generate_mock_response(messages, model, temperature, max_tokens)

    async def _generate_mock_response(
        self,
        messages: List[Message],
        model: str,
        temperature: float,
        max_tokens: int
    ) -> ChatResponse:
        """Generate mock response for demo purposes"""

        user_message = messages[-1].content if messages else ""

        # Generate contextual mock response
        mock_responses = {
            "hello": "Hello! I'm an AI chatbot assistant. How can I help you today?",
            "how are you": "I'm functioning well, thank you for asking! How can I assist you?",
            "what can you do": "I can help you with various tasks including answering questions, providing information, assisting with problem-solving, and engaging in conversations. What would you like to know?",
            "default": f"Thank you for your message: '{user_message}'. I'm currently running in demo mode. To enable full AI capabilities, please configure your OpenAI or Anthropic API keys in the .env file. How else can I assist you?"
        }

        # Find appropriate response
        response_text = mock_responses.get("default")
        for key, value in mock_responses.items():
            if key in user_message.lower():
                response_text = value
                break

        assistant_message = Message(
            role=MessageRole.ASSISTANT,
            content=response_text,
            timestamp=datetime.now(timezone.utc)
        )

        return ChatResponse(
            message=assistant_message,
            model=f"{model} (demo mode)",
            usage={"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
            timestamp=datetime.now(timezone.utc)
        )

    def get_available_models(self) -> List[str]:
        """Get list of available AI models"""
        models = ["gpt-3.5-turbo (demo)", "gpt-4 (demo)", "claude-3-sonnet (demo)"]

        if self.openai_available:
            models.extend(["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"])

        if self.anthropic_available:
            models.extend(["claude-3-opus-20240229", "claude-3-sonnet-20240229", "claude-3-haiku-20240307"])

        return models

    def create_conversation(self) -> str:
        """Create a new conversation"""
        conversation_id = f"conv_{uuid.uuid4().hex[:12]}"
        now = datetime.now(timezone.utc)

        self.conversations[conversation_id] = ConversationHistory(
            conversation_id=conversation_id,
            messages=[],
            created_at=now,
            updated_at=now
        )

        logger.info(f"Created conversation: {conversation_id}")
        return conversation_id

    def get_conversation_history(self, conversation_id: str) -> ConversationHistory:
        """Get conversation history"""
        if conversation_id not in self.conversations:
            raise ValueError(f"Conversation {conversation_id} not found")

        return self.conversations[conversation_id]

    def add_message_to_conversation(
        self,
        conversation_id: str,
        message: Message
    ) -> None:
        """Add message to conversation history"""
        if conversation_id not in self.conversations:
            raise ValueError(f"Conversation {conversation_id} not found")

        self.conversations[conversation_id].messages.append(message)
        self.conversations[conversation_id].updated_at = datetime.now(timezone.utc)


