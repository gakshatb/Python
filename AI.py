import os
import time
from dotenv import load_dotenv
load_dotenv()
import requests
from openai import OpenAI

class AIPipeClient:
    def __init__(self, api_key=os.getenv("AIPIPE_TOKEN"), provider="openai"):
        """
        Initialize AI Pipe Client
        
        provider:
            "openai"     -> https://aipipe.org/openai/v1
            "openrouter" -> https://aipipe.org/openrouter/v1
        """
        self.api_key = api_key
        
        if provider == "openrouter":
            self.base_url = "https://aipipe.org/openrouter/v1"
        else:
            self.base_url = "https://aipipe.org/openai/v1"

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )

    # ===============================
    # 1. SIMPLE CHAT
    # ===============================
    def chat(self, prompt, model="gpt-4o-mini", max_tokens=500):
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_completion_tokens=max_tokens
            )
            return response.choices[0].message.content

        except Exception as e:
            return f"[ERROR] Chat failed: {str(e)}"

    # ===============================
    # 2. MULTI-TURN CONVERSATION
    # ===============================
    def chat_conversation(self, messages, model="gpt-5-nano"):
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=messages
            )
            return response.choices[0].message.content

        except Exception as e:
            return f"[ERROR] Conversation failed: {str(e)}"

    # ===============================
    # 3. RESPONSES API (NEW)
    # ===============================
    def generate_text(self, prompt, model="gpt-4o-mini"):
        try:
            response = self.client.responses.create(
                model=model,
                input=prompt
            )
            return response.output[0].content[0].text

        except Exception as e:
            return f"[ERROR] Text generation failed: {str(e)}"

    # ===============================
    # 4. EMBEDDINGS
    # ===============================
    def get_embedding(self, text, model="text-embedding-3-small"):
        try:
            response = self.client.embeddings.create(
                model=model,
                input=text
            )
            return response.data[0].embedding

        except Exception as e:
            return f"[ERROR] Embedding failed: {str(e)}"

    # ===============================
    # 5. USAGE TRACKING
    # ===============================
    def get_usage(self):
        try:
            url = "https://aipipe.org/usage"
            headers = {"Authorization": f"Bearer {self.api_key}"}
            
            response = requests.get(url, headers=headers)
            return response.json()

        except Exception as e:
            return f"[ERROR] Usage fetch failed: {str(e)}"

    # ===============================
    # 6. PRETTY USAGE PRINT
    # ===============================
    def print_usage(self):
        usage = self.get_usage()
        
        if isinstance(usage, dict):
            print("\n===== AI PIPE USAGE =====")
            print(f"Email      : {usage.get('email')}")
            print(f"Total Cost : ${usage.get('cost')}")
            print(f"Limit      : ${usage.get('limit')}")
            print("\nDaily Usage:")
            
            for day in usage.get("usage", []):
                print(f"  {day['date']} → ${day['cost']}")
            print("=========================\n")
        else:
            print(usage)

    # ===============================
    # 7. STREAMING CHAT (ADVANCED)
    # ===============================
    def stream_chat(self, prompt, model="gpt-4o-mini"):
        try:
            stream = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                stream=True
            )
            full_text = ""
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    t = chunk.choices[0].delta.content
                    print(t, end="", flush=True)
                    time.sleep(0.05)
                    full_text += t
            return full_text
        except Exception as e:
            print(f"[ERROR] Streaming failed: {str(e)}")
            return None


ai = AIPipeClient()

# # 1. Simple Chat
# print(ai.chat("What is Artificial Intelligence?"))

# # 2. Conversation
# messages = [
#     {"role": "user", "content": "What is Python?"},
#     {"role": "assistant", "content": "pert"},
#     {"role": "user", "content": "Show me a simple Python code example to get sum of first n natural numbers."}
# ]
# reply = ai.chat_conversation(messages)
# print(reply)

# # 3. Text Generation
# print(ai.generate_text("Write a short poem"))

# # 4. Embeddings

# vec = ai.get_embedding("Hello world")
# print(len(vec))

# # 5. Usage
# ai.print_usage()

# 6. Streaming (live typing)
# ai.stream_chat("Let Me Step By Step Recipe To Make A Cake")
ai.stream_chat("Start timer of 1000 seconds and tell me when it's done you can count down for me as well")