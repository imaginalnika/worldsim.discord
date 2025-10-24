import os
from anthropic import Anthropic

client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

def chat_response(chat_messages, system=None):
    kwargs = {
        "model": "claude-sonnet-4-5",
        "max_tokens": 8192,
        "messages": chat_messages
    }
    if system:
        kwargs["system"] = system
    response = client.messages.create(**kwargs)
    return response.content[0].text

def llm(prompt, system=None):
    return chat_response([{"role": "user", "content": prompt}], system=system)
