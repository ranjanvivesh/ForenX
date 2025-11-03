# UFDR Analysis Tool - AI-Powered Forensic Data Analysis

## 🎯 What is This?

This tool helps you analyze UFDR (Universal Forensic Extraction Device Report) files using AI. Instead of manually searching through huge JSON files containing calls, chats, images, and videos from seized devices, you can just ask questions in plain English like:

- "Show me all call logs from January 2025"
- "Give me details of all WhatsApp chats"
- "List all images taken on a specific date"

The AI agent understands your question, searches the data, and gives you the answer!

---

## 📚 What You Need to Know (Beginner Concepts)

### 1. **Python**
Python is a programming language - think of it as the language we use to talk to computers. It's easy to learn and very popular for AI projects.

### 2. **JSON**
JSON is a way to store data in a structured format. Your UFDR reports are in JSON format - basically text files that organize data in a readable way.

### 3. **LLM (Large Language Model)**
An AI model that understands and generates human language. We'll use **Ollama** to run open-source LLMs on your computer.

### 4. **Streamlit**
A tool that creates web interfaces easily. This is what makes the pretty user interface you interact with.

### 5. **LangChain**
A framework that makes it easier to work with LLMs - it helps connect your questions to the data.

---

## 🛠️ Step-by-Step Setup Guide

### Step 1: Install Python

1. Go to [python.org](https://www.python.org/downloads/)
2. Download Python 3.10 or newer
3. **IMPORTANT**: During installation, check the box that says "Add Python to PATH"
4. Click "Install Now"
5. After installation, open PowerShell and type:
   ```powershell
   python --version
   ```
   You should see something like `Python 3.10.0`

### Step 2: Install Ollama (Our AI Engine)

1. Go to [ollama.ai](https://ollama.ai)
2. Download Ollama for Windows
3. Install it like any other program
4. After installation, open PowerShell and type:
   ```powershell
   ollama --version
   ```
5. Download an AI model (we'll use Llama 3.2 - it's free and works well):
   ```powershell
   ollama pull llama3.2
   ```
   This will take some time (it's downloading the AI brain!)

**Alternative Models You Can Try:**
- `ollama pull mistral` - Fast and efficient
- `ollama pull phi3` - Smaller, works on less powerful computers
- `ollama pull llama3.1` - More powerful version

### Step 3: Set Up the Project

1. Open PowerShell
2. Navigate to where you want to create the project:
   ```powershell
   cd C:\
   ```
3. The project folder is already created! Go to `C:\ufdr-analysis-tool`
4. Install required Python packages:
   ```powershell
   cd C:\ufdr-analysis-tool
   pip install -r requirements.txt
   ```

### Step 4: Run the Application

```powershell
streamlit run app.py
```

A web browser will automatically open showing your AI analysis tool!

---

## 📖 How to Use

### Using the Tool

1. **Start the app** (as shown in Step 4 above)
2. **Upload your UFDR JSON file** using the file uploader
3. **Ask questions** in the text box like:
   - "How many call logs are there?"
   - "Show me all WhatsApp chats"
   - "Give me details of video files"
4. **Get instant answers** from the AI!

### Working with Your Own UFDR Files

Your UFDR JSON file should have a structure like:

```json
{
  "device_info": {...},
  "extraction_info": {...},
  "call_logs": [...],
  "messages": [...],
  "media": [...],
  "contacts": [...]
}
```

The tool will automatically understand this structure and answer your questions!

---

## 🏗️ Project Structure

```
ufdr-analysis-tool/
│
├── app.py                  # Main application (the brain)
├── ufdr_parser.py          # Handles JSON parsing (reads the data)
├── ai_agent.py             # AI logic (understands your questions)
├── requirements.txt        # List of packages to install
├── sample_ufdr.json        # Example data to test with
├── README.md               # This guide!
└── setup.ps1               # Quick setup script
```

---

## 🔧 Troubleshooting

### Problem: "python is not recognized"
**Solution**: Python wasn't added to PATH. Reinstall Python and check "Add Python to PATH"

### Problem: "streamlit is not recognized"
**Solution**: Run `pip install -r requirements.txt` again

### Problem: "Connection error with Ollama"
**Solution**: Make sure Ollama is running. Type `ollama serve` in PowerShell

### Problem: AI gives weird answers
**Solution**: Try a different model. Some models work better than others:
```powershell
ollama pull mistral
```
Then change the model in `ai_agent.py` (line 15)

### Problem: App is slow
**Solution**: 
- Use a smaller model like `phi3`
- Close other programs to free up memory
- Your computer might need more RAM (8GB minimum recommended)

---

## 🚀 Advanced Features (Optional)

### Using Different AI Models

Edit `ai_agent.py` and change line 15:
```python
model = "llama3.2"  # Change this to "mistral" or "phi3"
```

### Adding More Data Types

Edit `ufdr_parser.py` to handle additional data types from your UFDR reports.

---

## 📊 Understanding the Code (for Learning)

### app.py
This is the main file that creates the web interface. It:
1. Shows the upload button
2. Takes your question
3. Calls the AI agent
4. Shows the answer

### ufdr_parser.py
This file reads and processes your JSON data. It:
1. Opens the JSON file
2. Extracts different types of data (calls, messages, etc.)
3. Formats it in a way the AI can understand

### ai_agent.py
This is where the AI magic happens. It:
1. Takes your question
2. Looks at the data
3. Uses the LLM to understand what you want
4. Generates an answer

---

## 🤝 Need Help?

### Learning Resources

1. **Python Basics**: [python.org/about/gettingstarted](https://python.org/about/gettingstarted/)
2. **JSON Format**: [json.org](https://www.json.org/)
3. **Streamlit Tutorial**: [docs.streamlit.io](https://docs.streamlit.io/)
4. **LangChain Docs**: [python.langchain.com](https://python.langchain.com/)

### Common Questions

**Q: Do I need an internet connection?**
A: Only for initial setup and downloading models. After that, everything runs locally on your computer!

**Q: Is my data private?**
A: YES! Unlike ChatGPT, this runs completely on your computer. No data is sent to the internet.

**Q: Can I use this for other types of reports?**
A: Absolutely! Just modify the parser to handle your JSON structure.

**Q: What computer specs do I need?**
A: Minimum: 8GB RAM, any modern processor. Recommended: 16GB RAM, dedicated GPU.

---

## 📝 License

This is an open-source project. Feel free to use, modify, and distribute!

---

## 🎓 Next Steps for Learning

1. **Start Simple**: Run the tool with the sample data
2. **Understand the Flow**: Read through the code comments
3. **Make Small Changes**: Try changing the color scheme in `app.py`
4. **Experiment**: Try different AI models
5. **Build On It**: Add new features like data export, charts, etc.

---

**Remember**: Everyone starts as a beginner. Take it one step at a time, and don't be afraid to experiment! The best way to learn is by doing. 🚀
