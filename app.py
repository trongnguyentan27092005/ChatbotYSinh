"""
Flask web server for ChatbotYSinh
"""

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from chatbot import HealthChatbot
import secrets
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(16))
CORS(app)

# Store chatbot instances per session
chatbots = {}


def get_chatbot():
    """Get or create a chatbot instance for the current session."""
    session_id = session.get('session_id')
    if not session_id:
        session_id = secrets.token_hex(8)
        session['session_id'] = session_id
    
    if session_id not in chatbots:
        chatbots[session_id] = HealthChatbot()
    
    return chatbots[session_id]


@app.route('/')
def index():
    """Render the main chat interface."""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages from the user."""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        chatbot = get_chatbot()
        response = chatbot.get_response(user_message)
        
        return jsonify({
            'response': response,
            'success': True
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset the conversation."""
    try:
        chatbot = get_chatbot()
        chatbot.reset_conversation()
        
        return jsonify({
            'message': 'Conversation reset successfully',
            'success': True
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/api/history', methods=['GET'])
def history():
    """Get conversation history."""
    try:
        chatbot = get_chatbot()
        conversation_history = chatbot.get_conversation_history()
        
        return jsonify({
            'history': conversation_history,
            'success': True
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
