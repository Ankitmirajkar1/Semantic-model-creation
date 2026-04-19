"""LLM client for Groq/OpenAI API calls. Reads API keys from environment variables."""
import os
import json
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class LLMClient:
    """Lightweight LLM client supporting Groq and OpenAI APIs via environment variables."""
    
    def __init__(self):
        self.groq_key = os.environ.get('GROQ_API_KEY')
        self.openai_key = os.environ.get('OPENAI_API_KEY')
        self.groq_endpoint = os.environ.get('GROQ_API_ENDPOINT', 'https://api.groq.com/openai/v1/chat/completions')
        self.openai_endpoint = os.environ.get('OPENAI_API_ENDPOINT', 'https://api.openai.com/v1/chat/completions')
    
    def available(self) -> bool:
        """Check if any API is configured."""
        return bool(self.groq_key or self.openai_key)
    
    def call_groq(self, prompt: str, model: str = 'openai/gpt-oss-120b') -> Optional[str]:
        """Call Groq API. Returns response text or None if key not configured."""
        if not self.groq_key:
            return None
        
        try:
            import requests
        except ImportError:
            return None
        
        headers = {
            'Authorization': f'Bearer {self.groq_key}',
            'Content-Type': 'application/json'
        }
        payload = {
            'model': model,
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': 500,
            'temperature': 0.7
        }
        
        try:
            resp = requests.post(self.groq_endpoint, headers=headers, json=payload, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            return data['choices'][0]['message']['content']
        except Exception as e:
            print(f'Groq API error: {e}')
            return None
    
    def call_openai(self, prompt: str, model: str = 'gpt-3.5-turbo') -> Optional[str]:
        """Call OpenAI API. Returns response text or None if key not configured."""
        if not self.openai_key:
            return None
        
        try:
            import requests
        except ImportError:
            return None
        
        headers = {
            'Authorization': f'Bearer {self.openai_key}',
            'Content-Type': 'application/json'
        }
        payload = {
            'model': model,
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': 500,
            'temperature': 0.7
        }
        
        try:
            resp = requests.post(self.openai_endpoint, headers=headers, json=payload, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            return data['choices'][0]['message']['content']
        except Exception as e:
            print(f'OpenAI API error: {e}')
            return None
    
    def suggest_table_description(self, table_name: str, columns: list) -> Optional[str]:
        """Use LLM to suggest a table description based on name and columns."""
        col_str = ', '.join(columns)
        prompt = f"""Given a table named "{table_name}" with columns: {col_str}, 
provide a brief 1-2 sentence business description for this table. Be concise."""
        
        # Try Groq first, then OpenAI
        result = self.call_groq(prompt) or self.call_openai(prompt)
        return result
    
    def suggest_measures(self, table_name: str, columns: list) -> Optional[list]:
        """Use LLM to suggest DAX measures for a table."""
        col_str = ', '.join(columns)
        prompt = f"""Given a table named "{table_name}" with columns: {col_str}, 
suggest 2-3 useful DAX measures as JSON array with fields "name" and "expression".
Example: [{{"name": "Total Sales", "expression": "SUM('Sales'[Amount])"}}]
Return only valid JSON, no markdown."""
        
        result = self.call_groq(prompt) or self.call_openai(prompt)
        if result:
            try:
                return json.loads(result.strip('```json').strip('```').strip())
            except:
                pass
        return None
