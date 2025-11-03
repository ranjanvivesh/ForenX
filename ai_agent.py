"""
AI Agent - LLM-Powered Query Interface
This file contains the AI logic that understands your questions and generates answers.

For beginners: This is where the "magic" happens. The AI agent takes your question,
looks at the data, and figures out how to answer you in plain English.
"""

import json
from typing import Dict, List, Any
import ollama
from ufdr_parser import UFDRParser


class UFDRAnalysisAgent:
    """
    An AI agent that can answer questions about UFDR data using natural language.
    
    This class uses an LLM (Large Language Model) running through Ollama to
    understand user questions and provide intelligent answers.
    """
    
    def __init__(self, parser: UFDRParser, model_name: str = "llama3.2"):
        """
        Initialize the AI agent.
        
        Args:
            parser: UFDRParser instance with loaded data
            model_name: Name of the Ollama model to use (default: llama3.2)
        """
        self.parser = parser
        self.model_name = model_name
        self.conversation_history = []
        
        # System prompt - this tells the AI how to behave
        self.system_prompt = """You are an expert forensic data analyst assistant. 
Your job is to help analyze UFDR (Universal Forensic Extraction Device Report) data.

You have access to data from a seized digital device including:
- Call logs (incoming, outgoing, missed calls)
- Messages (SMS, WhatsApp, Telegram, etc.)
- Contacts
- Media files (images, videos, audio)
- Installed applications
- Location history (GPS coordinates and timestamps)
- Browser history
- User accounts
- WiFi networks
- Calendar events
- GPS data embedded in photos/videos

When answering questions:
1. Be precise and factual
2. Provide specific counts and details when available
3. If you don't have the exact information, say so clearly
4. Format your answers in a clear, organized way
5. Use bullet points or numbered lists when appropriate
6. If the user asks for "all" data, provide a summary (not the entire dataset)
7. For date-based queries, be specific about the time period
8. Always maintain a professional tone
9. For location queries, mention both dedicated location history AND GPS data from media files

Remember: This is forensic data, so accuracy is critical."""
    
    def _create_context(self) -> str:
        """
        Create context for the LLM by formatting the UFDR data.
        
        Returns:
            Formatted string with data summary and details
        """
        # Get formatted summary from parser
        context = self.parser.format_for_llm()
        
        return context
    
    def _build_prompt(self, user_question: str) -> str:
        """
        Build the complete prompt to send to the LLM.
        
        Args:
            user_question: The user's question
        
        Returns:
            Complete prompt with system instructions, context, and question
        """
        context = self._create_context()
        
        prompt = f"""{self.system_prompt}

Here is the UFDR data you're analyzing:

{context}

User Question: {user_question}

Please provide a clear, accurate answer based on the data above. If you need to reference specific data points, do so. If the data doesn't contain the information needed to answer the question, say so clearly."""
        
        return prompt
    
    def _extract_relevant_data(self, user_question: str) -> Dict[str, Any]:
        """
        Extract specific data based on keywords in the question.
        This helps provide more detailed answers for specific queries.
        
        Args:
            user_question: The user's question
        
        Returns:
            Dictionary with relevant data
        """
        question_lower = user_question.lower()
        relevant_data = {}
        
        # Check for specific data type requests
        if any(word in question_lower for word in ['call', 'calls', 'phone']):
            relevant_data['call_logs'] = self.parser.get_call_logs()
        
        if any(word in question_lower for word in ['message', 'messages', 'sms', 'whatsapp', 'chat', 'text']):
            relevant_data['messages'] = self.parser.get_messages()
        
        if any(word in question_lower for word in ['contact', 'contacts', 'number', 'numbers']):
            relevant_data['contacts'] = self.parser.get_contacts()
        
        if any(word in question_lower for word in ['media', 'image', 'images', 'photo', 'photos', 'video', 'videos']):
            relevant_data['media'] = self.parser.get_media()
        
        if any(word in question_lower for word in ['app', 'apps', 'application', 'applications', 'software']):
            relevant_data['apps'] = self.parser.get_apps()
        
        if any(word in question_lower for word in ['location', 'locations', 'gps', 'where', 'place', 'places', 'coordinate', 'coordinates']):
            relevant_data['location_history'] = self.parser.get_location_history()
            relevant_data['media_with_gps'] = self.parser.get_locations_from_media()
        
        if any(word in question_lower for word in ['browser', 'history', 'web', 'website', 'url', 'visited']):
            relevant_data['browser_history'] = self.parser.get_browser_history()
        
        if any(word in question_lower for word in ['account', 'accounts', 'login', 'user']):
            relevant_data['accounts'] = self.parser.get_accounts()
        
        if any(word in question_lower for word in ['wifi', 'wi-fi', 'network', 'networks']):
            relevant_data['wifi_networks'] = self.parser.get_wifi_networks()
        
        if any(word in question_lower for word in ['calendar', 'event', 'events', 'appointment', 'appointments']):
            relevant_data['calendar_events'] = self.parser.get_calendar_events()
        
        # If asking for "all" or "everything", include summary
        if any(word in question_lower for word in ['all', 'everything', 'summary', 'overview']):
            relevant_data['summary'] = self.parser.get_summary()
        
        return relevant_data
    
    def query(self, user_question: str) -> str:
        """
        Process a user question and return an AI-generated answer.
        
        This is the main method you call to get answers from the AI.
        
        Args:
            user_question: The question to ask about the UFDR data
        
        Returns:
            AI-generated answer as a string
        """
        try:
            # Extract relevant data for more detailed context
            relevant_data = self._extract_relevant_data(user_question)
            
            # Build the complete prompt
            base_prompt = self._build_prompt(user_question)
            
            # Add specific data if extracted
            if relevant_data:
                base_prompt += "\n\nAdditional Relevant Data:\n"
                for key, value in relevant_data.items():
                    if key == 'summary':
                        base_prompt += f"\n{json.dumps(value, indent=2)}\n"
                    else:
                        # Limit to first 10 items to avoid overwhelming the LLM
                        limited_value = value[:10] if len(value) > 10 else value
                        base_prompt += f"\n{key.upper()} (showing first {len(limited_value)} of {len(value)}):\n"
                        base_prompt += f"{json.dumps(limited_value, indent=2)}\n"
            
            # Call the Ollama API
            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {
                        'role': 'user',
                        'content': base_prompt
                    }
                ]
            )
            
            # Extract the answer
            answer = response['message']['content']
            
            # Add to conversation history
            self.conversation_history.append({
                'question': user_question,
                'answer': answer
            })
            
            return answer
        
        except Exception as e:
            # If something goes wrong, return a helpful error message
            error_message = f"Error processing your question: {str(e)}\n\n"
            error_message += "Troubleshooting tips:\n"
            error_message += "1. Make sure Ollama is running (run 'ollama serve' in a terminal)\n"
            error_message += f"2. Make sure the model '{self.model_name}' is downloaded (run 'ollama pull {self.model_name}')\n"
            error_message += "3. Try asking a simpler question\n"
            error_message += "4. Try a different model in the sidebar\n"
            
            return error_message
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """
        Get the history of questions and answers in this session.
        
        Returns:
            List of dictionaries with 'question' and 'answer' keys
        """
        return self.conversation_history
    
    def clear_history(self):
        """
        Clear the conversation history.
        Useful for starting a fresh conversation.
        """
        self.conversation_history = []


# Example usage (for testing purposes)
if __name__ == "__main__":
    print("AI Agent module loaded successfully!")
    print("This module should be imported by app.py, not run directly.")
    print("\nTo use this tool, run: streamlit run app.py")
