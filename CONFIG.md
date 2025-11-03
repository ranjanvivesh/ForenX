# Configuration Guide for UFDR Analysis Tool

This file explains how to customize and configure the tool for your needs.

---

## 📝 Basic Configuration

### Changing the AI Model

**Location:** Edit `ai_agent.py`, line 24

```python
# Default model
self.model_name = model_name  # Usually "llama3.2"
```

**Available models:**
- `llama3.2` - Best balance of speed and quality (default)
- `mistral` - Faster, good for quick queries
- `phi3` - Smallest, works on 8GB RAM computers
- `llama3.1` - More powerful, needs 16GB+ RAM

**How to change:**
1. Download new model: `ollama pull mistral`
2. Change in sidebar (no code edit needed!)

---

## 🎨 UI Customization

### Changing Page Title

**Location:** `app.py`, line 13

```python
st.set_page_config(
    page_title="UFDR Analysis Tool",  # Change this
    page_icon="🔍",  # Change this emoji
    layout="wide"
)
```

### Changing Colors

Streamlit uses themes. Create a folder `.streamlit` and add `config.toml`:

```toml
[theme]
primaryColor="#FF4B4B"
backgroundColor="#FFFFFF"
secondaryBackgroundColor="#F0F2F6"
textColor="#262730"
font="sans serif"
```

---

## 🔧 Advanced Configuration

### Adjusting AI Response Length

**Location:** `ai_agent.py`, line 83

Add parameters to the `ollama.chat()` call:

```python
response = ollama.chat(
    model=self.model_name,
    messages=[...],
    options={
        "temperature": 0.7,  # Lower = more focused, Higher = more creative
        "num_predict": 500,  # Maximum tokens in response
    }
)
```

### Adding Custom Data Types

If your UFDR reports have additional sections:

**Location:** `ufdr_parser.py`

Add a new method:

```python
def get_custom_data(self) -> List[Dict[str, Any]]:
    """
    Get your custom data type from the report.
    """
    return self.data.get('your_custom_section', [])
```

Then update `ai_agent.py` to include it in queries.

---

## 📊 Performance Tuning

### For Slower Computers

1. **Use smaller model:**
   ```powershell
   ollama pull phi3
   ```

2. **Limit data sent to AI:**
   
   **Location:** `ai_agent.py`, line 160
   ```python
   # Change from 10 to 5
   limited_value = value[:5] if len(value) > 5 else value
   ```

3. **Reduce UI complexity:**
   
   Comment out expandable sections in `app.py`

### For Faster Computers

1. **Use powerful model:**
   ```powershell
   ollama pull llama3.1:70b
   ```

2. **Enable GPU acceleration:**
   
   Ollama automatically uses GPU if available

3. **Increase context window:**
   
   **Location:** `ai_agent.py`
   ```python
   options={
       "num_ctx": 8192  # Larger context window
   }
   ```

---

## 🔒 Security Configuration

### File Upload Restrictions

**Location:** `app.py`, line 106

```python
uploaded_file = st.file_uploader(
    "Choose a JSON file",
    type=['json'],  # Only JSON allowed
    accept_multiple_files=False  # Only one file at a time
)
```

### Data Retention

By default, data is only stored in memory during the session.

To clear data when browser closes, it's automatic with Streamlit.

---

## 🌐 Network Configuration

### Running on Different Port

Default: Port 8501

**To change:**
```powershell
streamlit run app.py --server.port 8080
```

### Accessing from Other Computers

**Warning:** Only do this on secure networks!

```powershell
streamlit run app.py --server.address 0.0.0.0
```

Then access from other computers: `http://YOUR-IP:8501`

---

## 📁 File Paths Configuration

### Changing Sample Data Location

**Location:** `app.py`, line 125

```python
sample_path = Path(__file__).parent / "sample_ufdr.json"
# Change to:
sample_path = Path("C:/path/to/your/sample.json")
```

---

## 🧪 Development Configuration

### Enable Debug Mode

**Location:** `app.py`, top of file

```python
import streamlit as st

# Add this line
st.set_option('deprecation.showPyplotGlobalUse', False)

# Enable debug logs
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Auto-reload on Code Changes

Streamlit already does this! Just save your file and refresh browser.

---

## 📝 Logging Configuration

### Enable Query Logging

**Location:** `ai_agent.py`

Add after line 186:

```python
# Log the query and response
with open('query_log.txt', 'a', encoding='utf-8') as f:
    f.write(f"\n--- {datetime.now()} ---\n")
    f.write(f"Question: {user_question}\n")
    f.write(f"Answer: {answer}\n")
```

---

## 🎯 Model-Specific Configuration

### Llama 3.2 Settings (Default)

```python
options = {
    "temperature": 0.7,
    "num_predict": 500,
    "top_p": 0.9,
    "top_k": 40
}
```

### Mistral Settings (For Speed)

```python
options = {
    "temperature": 0.5,
    "num_predict": 300,
    "repeat_penalty": 1.1
}
```

### Phi3 Settings (For Low RAM)

```python
options = {
    "temperature": 0.6,
    "num_predict": 256,
    "num_ctx": 2048  # Smaller context
}
```

---

## 🔄 Updating Configuration

### Update Python Packages

```powershell
pip install -r requirements.txt --upgrade
```

### Update Ollama

Download latest version from: https://ollama.ai

### Update AI Models

```powershell
ollama pull llama3.2  # Re-downloads latest version
```

---

## 📋 Environment Variables (Optional)

Create a `.env` file in the project folder:

```env
# Ollama Configuration
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3.2

# Streamlit Configuration
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=localhost

# App Configuration
MAX_UPLOAD_SIZE=50  # MB
DEBUG_MODE=false
```

To use, install `python-dotenv` and add to `app.py`:

```python
from dotenv import load_dotenv
import os

load_dotenv()
model_name = os.getenv('OLLAMA_MODEL', 'llama3.2')
```

---

## 🆘 Reset to Default Configuration

If you've made changes and want to start over:

1. **Backup your custom UFDR files** (if any)
2. **Delete the project folder**
3. **Re-download all files from source**
4. **Run setup again**

---

## 📞 Configuration Support

Most users won't need to change configurations! The defaults work great for most cases.

Only modify if:
- You have specific performance needs
- You're developing new features
- You have unique data structures

---

*For more help, see README.md or TUTORIAL.md*
