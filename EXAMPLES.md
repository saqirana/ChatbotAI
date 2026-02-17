# API Usage Examples

This document provides comprehensive examples of using the AI Chatbot API.

## Table of Contents

1. [Basic Chat Request](#basic-chat-request)
2. [Multi-turn Conversations](#multi-turn-conversations)
3. [Using Different Models](#using-different-models)
4. [Advanced Parameters](#advanced-parameters)
5. [Error Handling](#error-handling)
6. [Python SDK Examples](#python-sdk-examples)

## Basic Chat Request

### Python

```python
import requests

url = "http://localhost:8000/api/v1/chat"
payload = {
    "messages": [
        {
            "role": "user",
            "content": "What is machine learning?"
        }
    ]
}

response = requests.post(url, json=payload)
print(response.json())
```

### JavaScript (Node.js)

```javascript
const axios = require('axios');

const url = 'http://localhost:8000/api/v1/chat';
const payload = {
    messages: [
        {
            role: 'user',
            content: 'What is machine learning?'
        }
    ]
};

axios.post(url, payload)
    .then(response => console.log(response.data))
    .catch(error => console.error(error));
```

### cURL

```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "What is machine learning?"
      }
    ]
  }'
```

## Multi-turn Conversations

```python
import requests

url = "http://localhost:8000/api/v1/chat"

# First message
messages = [
    {"role": "user", "content": "What is Python?"}
]

response = requests.post(url, json={"messages": messages})
assistant_reply = response.json()["message"]

# Add assistant response to conversation
messages.append(assistant_reply)
messages.append({"role": "user", "content": "Can you give me an example?"})

# Continue conversation
response = requests.post(url, json={"messages": messages})
print(response.json())
```

## Using Different Models

### GPT-3.5 Turbo

```python
payload = {
    "messages": [{"role": "user", "content": "Hello!"}],
    "model": "gpt-3.5-turbo"
}
```

### GPT-4

```python
payload = {
    "messages": [{"role": "user", "content": "Hello!"}],
    "model": "gpt-4"
}
```

### Claude 3 Sonnet

```python
payload = {
    "messages": [{"role": "user", "content": "Hello!"}],
    "model": "claude-3-sonnet-20240229"
}
```

## Advanced Parameters

### Adjusting Temperature

Temperature controls randomness (0.0 = deterministic, 2.0 = very random):

```python
payload = {
    "messages": [{"role": "user", "content": "Write a creative story"}],
    "temperature": 1.2  # More creative
}
```

### Limiting Response Length

```python
payload = {
    "messages": [{"role": "user", "content": "Explain AI"}],
    "max_tokens": 100  # Short response
}
```

### System Messages

```python
payload = {
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful Python programming tutor."
        },
        {
            "role": "user",
            "content": "How do I create a list?"
        }
    ]
}
```

## Error Handling

```python
import requests

try:
    response = requests.post(
        "http://localhost:8000/api/v1/chat",
        json={"messages": [{"role": "user", "content": "Hello"}]},
        timeout=30
    )
    response.raise_for_status()
    data = response.json()
    print(data)
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except Exception as e:
    print(f"Error: {e}")
```

## Python SDK Examples

### Complete Chat Application

```python
import requests
from typing import List, Dict

class ChatbotClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.messages: List[Dict] = []
    
    def chat(self, user_message: str, **kwargs) -> str:
        """Send a message and get response"""
        self.messages.append({
            "role": "user",
            "content": user_message
        })
        
        payload = {
            "messages": self.messages,
            **kwargs
        }
        
        response = requests.post(
            f"{self.base_url}/api/v1/chat",
            json=payload
        )
        response.raise_for_status()
        
        data = response.json()
        assistant_message = data["message"]
        self.messages.append(assistant_message)
        
        return assistant_message["content"]
    
    def reset(self):
        """Reset conversation"""
        self.messages = []
    
    def get_models(self) -> List[str]:
        """Get available models"""
        response = requests.get(f"{self.base_url}/api/v1/models")
        return response.json()["models"]


# Usage
if __name__ == "__main__":
    client = ChatbotClient()
    
    # Simple chat
    response = client.chat("What is AI?")
    print(response)
    
    # Continue conversation
    response = client.chat("Tell me more about neural networks")
    print(response)
    
    # Get available models
    models = client.get_models()
    print(f"Available models: {models}")
```

### Async Chat Client

```python
import aiohttp
import asyncio

async def chat_async(message: str):
    url = "http://localhost:8000/api/v1/chat"
    payload = {
        "messages": [{"role": "user", "content": message}]
    }
    
    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=payload) as response:
            data = await response.json()
            return data["message"]["content"]

# Usage
async def main():
    response = await chat_async("Hello!")
    print(response)

asyncio.run(main())
```

## Conversation Management

```python
import requests

base_url = "http://localhost:8000"

# Create conversation
response = requests.post(f"{base_url}/api/v1/conversations")
conversation_id = response.json()["conversation_id"]
print(f"Created conversation: {conversation_id}")

# Get conversation history
response = requests.get(f"{base_url}/api/v1/conversations/{conversation_id}")
history = response.json()
print(f"Conversation history: {history}")
```

## Rate Limiting and Best Practices

```python
import time
import requests
from typing import Optional

class RateLimitedClient:
    def __init__(self, base_url: str, requests_per_minute: int = 20):
        self.base_url = base_url
        self.min_interval = 60.0 / requests_per_minute
        self.last_request = 0
    
    def chat(self, message: str, **kwargs) -> Optional[dict]:
        """Send chat with rate limiting"""
        # Wait if needed
        elapsed = time.time() - self.last_request
        if elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)
        
        try:
            response = requests.post(
                f"{self.base_url}/api/v1/chat",
                json={
                    "messages": [{"role": "user", "content": message}],
                    **kwargs
                }
            )
            self.last_request = time.time()
            return response.json()
        except Exception as e:
            print(f"Error: {e}")
            return None

# Usage
client = RateLimitedClient("http://localhost:8000", requests_per_minute=20)
response = client.chat("Hello!")
```

