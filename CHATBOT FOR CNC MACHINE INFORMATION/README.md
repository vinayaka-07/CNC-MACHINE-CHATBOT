# CNC Machine Assistant Chatbot

A powerful, AI-powered chatbot designed to provide comprehensive information about CNC machines. This chatbot uses Google's Gemini AI model to answer questions about CNC machines, making it an invaluable tool for CNC machine operators and workers.

## 🌟 Features

- **AI-Powered Responses**: Utilizes Google's Gemini AI model for intelligent, context-aware responses
- **Real-time Interaction**: Instant responses to user queries
- **Modern Web Interface**: Clean, responsive design using Tailwind CSS
- **Comprehensive Knowledge**: Can answer a wide range of questions about:
  - CNC machine basics
  - Safety procedures
  - Maintenance guidelines
  - Operation instructions
  - Tool information
  - Material handling
  - Programming basics
  - Troubleshooting
  - Quality control
  - Machine setup

## 🛠️ Technical Stack

- **Backend**: Python with Flask framework
- **Frontend**: HTML, JavaScript, Tailwind CSS
- **AI Integration**: Google Gemini API
- **Environment Management**: Python-dotenv for secure API key handling

## 📋 Prerequisites

- Python 3.7 or higher
- Google Gemini API key
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone [repository-url]
   cd cnc-chatbot
   ```

2. **Create and activate a virtual environment (recommended)**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file in the project root
   - Add your Google API key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

## 💻 Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Access the chatbot**
   - Open your web browser
   - Navigate to `http://localhost:5000`

## 📁 Project Structure

```
cnc-chatbot/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (API key)
├── templates/         # HTML templates
│   └── index.html     # Main chat interface
└── README.md          # Project documentation
```

## 🔧 How It Works

1. **User Interface**
   - Users interact with the chatbot through a modern web interface
   - Messages are sent to the backend via AJAX requests

2. **Backend Processing**
   - Flask server receives user queries
   - Queries are processed and sent to the Gemini API
   - Responses are formatted and sent back to the frontend

3. **AI Integration**
   - Uses Google's Gemini AI model for natural language processing
   - Maintains context awareness for better conversation flow
   - Provides accurate, relevant information about CNC machines

## 🔒 Security Considerations

- API keys are stored securely in environment variables
- No sensitive data is stored on the server
- HTTPS recommended for production deployment

## 🚀 Future Enhancements

Potential improvements for future versions:
- User authentication
- Chat history storage
- Multi-language support
- Image recognition for CNC machine parts
- Integration with CNC machine documentation
- Voice input/output capabilities

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name/Organization

## 🙏 Acknowledgments

- Google Gemini AI for providing the AI capabilities
- Flask framework for the web application
- Tailwind CSS for the modern UI design 