# Quick Start Guide - UFDR Analysis Tool

**For absolute beginners who want to get started in 5 minutes!**

---

## ⚡ Super Quick Setup (If you already have Python & Ollama)

```powershell
# 1. Open PowerShell
cd C:\ufdr-analysis-tool

# 2. Install packages
pip install -r requirements.txt

# 3. Download AI model (one-time, takes 5-10 min)
ollama pull llama3.2

# 4. Run the app
streamlit run app.py
```

**Done!** Your browser opens automatically.

---

## 🆕 First Time Setup (15-20 minutes)

### Step 1: Install Python (5 min)
1. Go to https://www.python.org/downloads/
2. Download and run installer
3. ✅ **CHECK "Add Python to PATH"** ← Important!
4. Click "Install Now"

### Step 2: Install Ollama (5 min)
1. Go to https://ollama.ai
2. Download for Windows
3. Run installer
4. Open PowerShell and run:
   ```powershell
   ollama pull llama3.2
   ```
5. Wait for download (2GB)

### Step 3: Install Project Packages (3 min)
```powershell
cd C:\ufdr-analysis-tool
pip install -r requirements.txt
```

### Step 4: Run! (1 min)
```powershell
streamlit run app.py
```

Browser opens → Check "Use sample data" → Start asking questions!

---

## 📖 First-Time Usage

### Try These Questions:

**Basic:**
- "How many call logs are there?"
- "Show me all contacts"

**Intermediate:**
- "Give me details of calls to Alice Johnson"
- "Show me WhatsApp messages"

**Advanced:**
- "What apps were installed on the device?"
- "Show me media files from January 12"

---

## 🎯 Common Commands

### Start the app:
```powershell
cd C:\ufdr-analysis-tool
streamlit run app.py
```

### Stop the app:
Press `Ctrl + C` in PowerShell

### Update everything:
```powershell
pip install -r requirements.txt --upgrade
```

### Download different AI model:
```powershell
ollama pull mistral
```

---

## ❓ Quick Troubleshooting

### "python is not recognized"
→ Reinstall Python, check "Add Python to PATH"

### "streamlit is not recognized"
→ Run: `pip install -r requirements.txt`

### "Connection error with Ollama"
→ Open new PowerShell, run: `ollama serve`

### App is slow
→ Try smaller model: `ollama pull phi3`

---

## 📂 Project Structure

```
C:\ufdr-analysis-tool\
├── app.py               ← Main app (run this)
├── ufdr_parser.py       ← Data handler
├── ai_agent.py          ← AI brain
├── requirements.txt     ← Dependencies
├── sample_ufdr.json     ← Test data
├── README.md            ← Full guide
├── TUTORIAL.md          ← Detailed tutorial
└── setup.ps1            ← Auto-setup script
```

---

## 🔥 Pro Tips

1. **Use sample data first** to learn how it works
2. **Start with simple questions** before complex ones
3. **Check the sidebar** for model selection
4. **Read error messages carefully** - they tell you what's wrong
5. **Keep PowerShell window open** while using the app

---

## 📚 Want to Learn More?

- **Full Tutorial:** Open `TUTORIAL.md`
- **Configuration:** Open `CONFIG.md`
- **Complete Guide:** Open `README.md`

---

## 🎓 What You're Learning

- **Python basics** - Running Python programs
- **AI/LLM usage** - Working with language models
- **Web apps** - Using Streamlit
- **Data analysis** - Processing JSON files
- **Command line** - Using PowerShell

---

## 🆘 Need Help?

1. Read the error message
2. Check `README.md` troubleshooting section
3. Read `TUTORIAL.md` for detailed explanations
4. Google the exact error message
5. Check if Python/Ollama are properly installed

---

## ✅ Success Checklist

- [ ] Python installed and in PATH
- [ ] Ollama installed
- [ ] AI model downloaded (llama3.2)
- [ ] Python packages installed
- [ ] App runs without errors
- [ ] Sample data loads successfully
- [ ] AI answers questions correctly

---

**That's it! You're ready to analyze UFDR reports with AI! 🚀**

*Questions? Check README.md or TUTORIAL.md for detailed help.*
