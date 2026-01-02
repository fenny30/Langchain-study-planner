# AI Student Planner

A LangChain-powered Streamlit application that generates personalized study plans using Google's Gemini AI.

## Features

- 📘 Generate personalized study plans based on your input
- 🤖 Powered by Google Gemini AI (gemini-2.5-flash)
- 📝 Export study plans as downloadable text files
- 🎯 Hour-by-hour planning with breaks
- 💡 Productivity tips and motivation

## Requirements

### Python Dependencies
```bash
streamlit>=1.28.0
langchain>=0.1.0
langchain-google-genai>=1.0.0
langchain-core>=0.1.0
python-dotenv>=1.0.0
```

### API Key
- Google Gemini API Key required
- Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd langchain-demo
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create a .env file
GEMINI_API_KEY=your_gemini_api_key_here
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser and navigate to `http://localhost:8501`

3. Fill in your details:
   - Your Name
   - Subject/Course
   - Available Study Hours (1-12)
   - Today's Goal

4. Click "Generate Study Plan" to get your personalized plan

5. Download your study plan as a text file

## Project Structure

```
langchain-demo/
├── app.py              # Main Streamlit application
├── .env                # Environment variables (API keys)
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── .gitignore         # Git ignore file
```

## How It Works

1. **Input Collection**: User provides name, subject, study hours, and goals
2. **AI Processing**: LangChain processes the input using Gemini AI
3. **Plan Generation**: Creates structured study plans with breaks and tips
4. **File Export**: Saves plans as timestamped text files

## Example Output

The app generates study plans in this format:
- 📘 Student details
- 📘 Study Plan (hour-by-hour)
- 🧩 Tasks
- 🧠 Productivity Tips
- 🔥 Motivation

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.
