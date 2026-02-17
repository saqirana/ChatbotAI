from fastapi import FastAPI

from app.chatbot import ChatbotService
from app.models import ChatRequest, ChatResponse, Message, ConversationHistory
from app.config import Settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="AI Chatbot API",
    description="A professional AI-powered chatbot service supporting multiple AI providers",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize settings and chatbot service
settings = Settings()
chatbot_service = ChatbotService(settings)


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "AI Chatbot API",
        "version": "1.0.0",
        "status": "operational",
        "timestamp": datetime.utcnow().isoformat(),
        "endpoints": {
            "chat": "/api/v1/chat",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "AI Chatbot API"
    }


@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a chat request and return AI-generated response

    Args:
        request: ChatRequest containing message and optional conversation history

    Returns:
        ChatResponse with AI-generated message
    """
    try:
        logger.info(f"Received chat request with {len(request.messages)} message(s)")

        response = await chatbot_service.generate_response(
            messages=request.messages,
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )

        return response

    except Exception as e:
        logger.error(f"Error processing chat request: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat request: {str(e)}"
        )


@app.get("/api/v1/models")
async def get_available_models():
    """Get list of available AI models"""
    return {
        "models": chatbot_service.get_available_models(),
        "default_model": settings.DEFAULT_MODEL
    }


@app.post("/api/v1/conversations")
async def create_conversation():
    """Create a new conversation"""
    conversation_id = chatbot_service.create_conversation()
    return {
        "conversation_id": conversation_id,
        "created_at": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/v1/conversations/{conversation_id}")
async def get_conversation(conversation_id: str):
    """Get conversation history"""
    try:
        history = chatbot_service.get_conversation_history(conversation_id)
        return history
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
