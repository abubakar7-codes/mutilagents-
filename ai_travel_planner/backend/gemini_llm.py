"""
Custom Gemini LLM wrapper for CrewAI
"""
import google.generativeai as genai
import os
from typing import Any, Dict, List, Optional
from crewai.llm import LLM
from mock_llm import MockLLM
from dotenv import load_dotenv

# Load environment variables from .env file
try:
    load_dotenv("../.env")
except:
    # Fallback: set the API key directly
    # os.environ["GEMINI_API_KEY"] = "AIzaSyBO6ToqpnE1e3RUwRXr23lXY-jnCUAAlts"  # Commented out to force MockLLM
    pass


class GeminiLLM(LLM):
    """Custom Gemini LLM wrapper for CrewAI"""
    
    def __init__(self, model_name: str = "gemini-1.5-flash", **kwargs):
        super().__init__(model_name, **kwargs)
        
        # Configure Gemini - Force MockLLM due to quota limits
        api_key = os.getenv("GEMINI_API_KEY", "AIzaSyCd1kULR1olS-4yBZsxGDWwzFrKBA0MbPU")
        if not api_key:
            print("⚠️  WARNING: GEMINI_API_KEY not found. Using MockLLM for testing.")
            self.mock_llm = MockLLM()
            self.use_mock = True
            return
        
        # Force MockLLM usage due to quota limits
        print("⚠️  WARNING: Using MockLLM due to quota limits. Gemini API quota exceeded.")
        self.mock_llm = MockLLM()
        self.use_mock = True
        return
    
    def call(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Call the Gemini model with messages"""
        if hasattr(self, 'use_mock') and self.use_mock:
            return self.mock_llm.call(messages, **kwargs)
        
        try:
            # Convert messages to a single prompt
            prompt = self._format_messages(messages)
            
            # Generate response
            response = self.model.generate_content(prompt)
            return response.text
        
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg or "quota" in error_msg.lower():
                print(f"⚠️  Gemini API quota exceeded, falling back to MockLLM: {error_msg[:100]}...")
            else:
                print(f"⚠️  Gemini API call failed, falling back to MockLLM: {error_msg}")
            if not hasattr(self, 'mock_llm'):
                self.mock_llm = MockLLM()
            return self.mock_llm.call(messages, **kwargs)
    
    def _format_messages(self, messages: List[Dict[str, str]]) -> str:
        """Format messages for Gemini"""
        formatted_prompt = ""
        
        for message in messages:
            role = message.get("role", "user")
            content = message.get("content", "")
            
            if role == "system":
                formatted_prompt += f"System: {content}\n\n"
            elif role == "user":
                formatted_prompt += f"User: {content}\n\n"
            elif role == "assistant":
                formatted_prompt += f"Assistant: {content}\n\n"
        
        return formatted_prompt.strip()
    
    def invoke(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Invoke method for compatibility"""
        return self.call(messages, **kwargs)
    
    def stream(self, messages: List[Dict[str, str]], **kwargs):
        """Stream method for compatibility"""
        if hasattr(self, 'use_mock') and self.use_mock:
            yield self.mock_llm.call(messages, **kwargs)
        else:
            # For now, just return the regular call
            yield self.call(messages, **kwargs)
