"""
ChatbotYSinh - A Health-related Chatbot Application
"""

import re
from typing import Dict, List, Tuple
import random


class HealthChatbot:
    """A simple health-related chatbot with pattern matching and responses."""
    
    def __init__(self):
        self.conversation_history = []
        self.user_name = None
        
        # Define conversation patterns and responses
        self.patterns = [
            # Greetings
            (r'(hi|hello|hey|chào|xin chào)', self._greeting_response),
            
            # Name introduction
            (r'(my name is|i am|tôi là|tên tôi là) (\w+)', self._name_response),
            
            # Health symptoms - Common cold/flu
            (r'(cough|ho|coughing)', self._cough_response),
            (r'(fever|sốt|sick|ốm)', self._fever_response),
            (r'(headache|đau đầu)', self._headache_response),
            (r'(stomach|bụng|đau bụng|stomachache)', self._stomach_response),
            
            # General health questions
            (r'(how|làm sao|cách|how to).*(healthy|khỏe|health|sức khỏe)', self._general_health_response),
            (r'(exercise|tập|workout|gym)', self._exercise_response),
            (r'(diet|ăn|food|thức ăn|nutrition)', self._diet_response),
            (r'(sleep|ngủ|insomnia|mất ngủ)', self._sleep_response),
            (r'(stress|căng thẳng|tired|mệt)', self._stress_response),
            
            # Emergency situations
            (r'(emergency|cấp cứu|chest pain|đau ngực|cannot breathe|can not breathe|khó thở)', self._emergency_response),
            
            # Farewell
            (r'(bye|goodbye|tạm biệt|see you)', self._farewell_response),
            
            # Thanks
            (r'(thank|thanks|cảm ơn|cám ơn)', self._thanks_response),
        ]
        
        # Default responses when no pattern matches
        self.default_responses = [
            "I'm here to help with health-related questions. Could you tell me more about your symptoms?",
            "I didn't quite understand that. Can you describe your health concern in different words?",
            "I'm a health chatbot. Feel free to ask about symptoms, health tips, or general wellness!",
            "Could you rephrase that? I can help with questions about health, symptoms, and wellness.",
        ]
    
    def _greeting_response(self, match) -> str:
        """Respond to greetings."""
        greetings = [
            "Hello! I'm your health assistant. How can I help you today?",
            "Hi there! I'm here to assist with your health questions. What can I do for you?",
            "Xin chào! I'm a health chatbot. How are you feeling today?",
            "Hey! Welcome to HealthBot. What health concerns do you have?",
        ]
        return random.choice(greetings)
    
    def _name_response(self, match) -> str:
        """Respond to name introduction."""
        self.user_name = match.group(2).capitalize()
        return f"Nice to meet you, {self.user_name}! How can I assist with your health today?"
    
    def _cough_response(self, match) -> str:
        """Respond to cough symptoms."""
        return ("If you have a cough, here are some tips:\n"
                "• Stay hydrated - drink plenty of water\n"
                "• Use honey (for adults) to soothe throat\n"
                "• Rest your voice\n"
                "• Use a humidifier\n"
                "• Avoid irritants like smoke\n"
                "If cough persists for more than 2 weeks or is severe, please consult a doctor.")
    
    def _fever_response(self, match) -> str:
        """Respond to fever symptoms."""
        return ("For fever management:\n"
                "• Rest and stay hydrated\n"
                "• Take fever-reducing medication (consult dosage)\n"
                "• Use cool compresses\n"
                "• Wear light clothing\n"
                "• Monitor temperature regularly\n"
                "⚠️ Seek immediate medical attention if fever is above 39.4°C (103°F) or lasts more than 3 days.")
    
    def _headache_response(self, match) -> str:
        """Respond to headache symptoms."""
        return ("For headache relief:\n"
                "• Rest in a quiet, dark room\n"
                "• Apply cold or warm compress\n"
                "• Stay hydrated\n"
                "• Avoid screen time\n"
                "• Practice relaxation techniques\n"
                "• Consider over-the-counter pain relievers\n"
                "If headaches are severe, frequent, or accompanied by other symptoms, see a doctor.")
    
    def _stomach_response(self, match) -> str:
        """Respond to stomach issues."""
        return ("For stomach discomfort:\n"
                "• Eat bland foods (rice, bananas, toast)\n"
                "• Stay hydrated with small sips\n"
                "• Avoid fatty or spicy foods\n"
                "• Rest and avoid lying down immediately after eating\n"
                "• Try ginger or peppermint tea\n"
                "Consult a doctor if pain is severe or persists for several days.")
    
    def _general_health_response(self, match) -> str:
        """Respond to general health questions."""
        return ("Here are key tips for staying healthy:\n"
                "✓ Balanced diet with fruits and vegetables\n"
                "✓ Regular exercise (150 minutes/week)\n"
                "✓ 7-9 hours of sleep\n"
                "✓ Stay hydrated (8 glasses of water daily)\n"
                "✓ Regular health check-ups\n"
                "✓ Manage stress effectively\n"
                "✓ Avoid smoking and excessive alcohol\n"
                "What specific aspect would you like to know more about?")
    
    def _exercise_response(self, match) -> str:
        """Respond to exercise questions."""
        return ("Exercise recommendations:\n"
                "• Aim for 150 minutes of moderate activity per week\n"
                "• Include cardio (walking, jogging, cycling)\n"
                "• Strength training 2-3 times per week\n"
                "• Flexibility exercises (stretching, yoga)\n"
                "• Start slowly and gradually increase intensity\n"
                "• Always warm up and cool down\n"
                "Consult a doctor before starting a new exercise program.")
    
    def _diet_response(self, match) -> str:
        """Respond to diet and nutrition questions."""
        return ("Healthy eating tips:\n"
                "• Eat a variety of colorful fruits and vegetables\n"
                "• Choose whole grains over refined\n"
                "• Include lean proteins (fish, poultry, legumes)\n"
                "• Limit processed foods and added sugars\n"
                "• Control portion sizes\n"
                "• Stay hydrated\n"
                "• Don't skip meals\n"
                "Consider consulting a nutritionist for personalized advice.")
    
    def _sleep_response(self, match) -> str:
        """Respond to sleep-related questions."""
        return ("For better sleep:\n"
                "• Maintain a consistent sleep schedule\n"
                "• Create a relaxing bedtime routine\n"
                "• Keep bedroom cool, dark, and quiet\n"
                "• Avoid screens 1 hour before bed\n"
                "• Limit caffeine and alcohol\n"
                "• Exercise regularly (but not before bed)\n"
                "• Manage stress and anxiety\n"
                "If insomnia persists, consult a healthcare provider.")
    
    def _stress_response(self, match) -> str:
        """Respond to stress-related concerns."""
        return ("Managing stress:\n"
                "• Practice deep breathing exercises\n"
                "• Try meditation or mindfulness\n"
                "• Regular physical activity\n"
                "• Maintain social connections\n"
                "• Get adequate sleep\n"
                "• Set realistic goals and priorities\n"
                "• Take breaks and practice self-care\n"
                "• Consider talking to a mental health professional if needed")
    
    def _emergency_response(self, match) -> str:
        """Respond to emergency situations."""
        return ("🚨 EMERGENCY SITUATION DETECTED! 🚨\n"
                "If you're experiencing:\n"
                "• Severe chest pain\n"
                "• Difficulty breathing\n"
                "• Severe bleeding\n"
                "• Loss of consciousness\n"
                "• Stroke symptoms\n\n"
                "CALL EMERGENCY SERVICES IMMEDIATELY!\n"
                "Emergency number: 115 (Vietnam) or your local emergency number\n"
                "This chatbot is not a substitute for emergency medical care!")
    
    def _farewell_response(self, match) -> str:
        """Respond to farewells."""
        name_part = f" {self.user_name}" if self.user_name else ""
        farewells = [
            f"Goodbye{name_part}! Take care of your health!",
            f"See you later{name_part}! Stay healthy!",
            f"Bye{name_part}! Remember to prioritize your wellbeing!",
            "Take care! Feel free to come back if you have more questions.",
        ]
        return random.choice(farewells)
    
    def _thanks_response(self, match) -> str:
        """Respond to thanks."""
        return random.choice([
            "You're welcome! Feel free to ask if you have more questions.",
            "Happy to help! Take care of your health!",
            "No problem! Stay healthy!",
            "Glad I could assist! Don't hesitate to reach out again.",
        ])
    
    def get_response(self, user_input: str) -> str:
        """
        Process user input and return appropriate response.
        
        Args:
            user_input: The user's message
            
        Returns:
            The chatbot's response
        """
        if not user_input or not user_input.strip():
            return "I didn't catch that. Could you say something?"
        
        user_input = user_input.strip().lower()
        self.conversation_history.append(('user', user_input))
        
        # Try to match patterns
        for pattern, response_func in self.patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                response = response_func(match)
                self.conversation_history.append(('bot', response))
                return response
        
        # No pattern matched, use default response
        response = random.choice(self.default_responses)
        self.conversation_history.append(('bot', response))
        return response
    
    def get_conversation_history(self) -> List[Tuple[str, str]]:
        """Return the conversation history."""
        return self.conversation_history
    
    def reset_conversation(self):
        """Reset the conversation history and user name."""
        self.conversation_history = []
        self.user_name = None


def main():
    """Main function for CLI version of the chatbot."""
    print("=" * 60)
    print("  Welcome to ChatbotYSinh - Your Health Assistant")
    print("=" * 60)
    print("\nI'm here to help with health questions and concerns.")
    print("Type 'quit' or 'exit' to end the conversation.\n")
    
    chatbot = HealthChatbot()
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nBot:", chatbot.get_response("goodbye"))
                print("\nThank you for using ChatbotYSinh!")
                break
            
            if not user_input:
                continue
            
            response = chatbot.get_response(user_input)
            print(f"\nBot: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nBot:", chatbot.get_response("goodbye"))
            print("\nThank you for using ChatbotYSinh!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Let's try again.\n")


if __name__ == "__main__":
    main()
