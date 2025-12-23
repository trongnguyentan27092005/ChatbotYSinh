# ChatbotYSinh 🏥

A health-focused chatbot application built with Python and Flask. This chatbot provides helpful information about common health concerns, symptoms, wellness tips, and general health advice.

## Features

- 💬 Interactive chat interface (both CLI and Web)
- 🏥 Health symptom information and advice
- 🏃 Exercise and fitness recommendations
- 🥗 Nutrition and diet tips
- 😴 Sleep management guidance
- 😌 Stress management techniques
- 🚨 Emergency situation detection
- 🌐 Bilingual support (English and Vietnamese)
- 📱 Responsive web design

## Technologies Used

- **Backend**: Python 3.x
- **Web Framework**: Flask
- **Frontend**: HTML, CSS, JavaScript
- **Pattern Matching**: Regular Expressions

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/trongnguyentan27092005/ChatbotYSinh.git
cd ChatbotYSinh
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Web Interface (Recommended)

1. Start the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Start chatting with the health assistant!

### Command Line Interface

For a simple CLI version:
```bash
python chatbot.py
```

Type your health questions and the chatbot will respond. Type `quit` or `exit` to end the conversation.

## Features Overview

### Health Topics Covered

- **Common Symptoms**: Cough, fever, headache, stomach issues
- **General Health**: Overall wellness tips and healthy lifestyle advice
- **Exercise**: Workout recommendations and fitness guidance
- **Nutrition**: Healthy eating tips and dietary advice
- **Sleep**: Better sleep habits and insomnia management
- **Stress**: Stress management techniques and mental wellness
- **Emergency**: Recognition of serious symptoms requiring immediate care

### Sample Questions

Try asking:
- "I have a cough, what should I do?"
- "How can I stay healthy?"
- "I'm having trouble sleeping"
- "What are some good exercises?"
- "I feel stressed"
- "Tips for healthy eating?"

## API Endpoints

### POST `/api/chat`
Send a message to the chatbot.

**Request:**
```json
{
  "message": "I have a headache"
}
```

**Response:**
```json
{
  "response": "For headache relief:\n• Rest in a quiet, dark room\n...",
  "success": true
}
```

### POST `/api/reset`
Reset the conversation history.

**Response:**
```json
{
  "message": "Conversation reset successfully",
  "success": true
}
```

### GET `/api/history`
Get the conversation history.

**Response:**
```json
{
  "history": [
    ["user", "hello"],
    ["bot", "Hi there! I'm here to assist..."]
  ],
  "success": true
}
```

## Project Structure

```
ChatbotYSinh/
├── app.py                 # Flask web application
├── chatbot.py            # Core chatbot logic
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html       # Web interface
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## Configuration

Environment variables:
- `PORT`: Server port (default: 5000)
- `DEBUG`: Debug mode (default: False)
- `SECRET_KEY`: Flask secret key for sessions

Example:
```bash
export PORT=8080
export DEBUG=True
python app.py
```

## Important Disclaimer

⚠️ **This chatbot is for informational purposes only and is NOT a substitute for professional medical advice, diagnosis, or treatment.**

- Always seek the advice of qualified health professionals with any questions you may have regarding a medical condition
- Never disregard professional medical advice or delay in seeking it because of something you have read in this chatbot
- If you think you may have a medical emergency, call your doctor or emergency services immediately

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Contact

- Repository: [ChatbotYSinh](https://github.com/trongnguyentan27092005/ChatbotYSinh)
- Author: trongnguyentan27092005

## Future Enhancements

- [ ] Integration with real medical databases
- [ ] Multi-language support expansion
- [ ] Voice input/output capabilities
- [ ] Appointment scheduling
- [ ] Symptom checker with decision trees
- [ ] Integration with telemedicine services
- [ ] User authentication and history persistence
