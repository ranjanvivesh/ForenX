# Quick Setup Script for UFDR Analysis Tool
# This script automates the installation process for Windows PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  UFDR Analysis Tool - Quick Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Step 1: Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python is installed: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python is not installed!" -ForegroundColor Red
    Write-Host "  Please install Python from: https://www.python.org/downloads/" -ForegroundColor Red
    Write-Host "  Make sure to check 'Add Python to PATH' during installation!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check if Ollama is installed
Write-Host "Step 2: Checking Ollama installation..." -ForegroundColor Yellow
try {
    $ollamaVersion = ollama --version 2>&1
    Write-Host "✓ Ollama is installed: $ollamaVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Ollama is not installed!" -ForegroundColor Red
    Write-Host "  Please install Ollama from: https://ollama.ai" -ForegroundColor Red
    Write-Host "  After installation, run: ollama pull llama3.2" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Install Python packages
Write-Host "Step 3: Installing Python packages..." -ForegroundColor Yellow
Write-Host "  This may take a few minutes..." -ForegroundColor Gray

try {
    pip install -r requirements.txt --quiet
    Write-Host "✓ Python packages installed successfully!" -ForegroundColor Green
} catch {
    Write-Host "✗ Failed to install Python packages!" -ForegroundColor Red
    Write-Host "  Try running manually: pip install -r requirements.txt" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check if Ollama models are available
Write-Host "Step 4: Checking Ollama models..." -ForegroundColor Yellow
$ollamaList = ollama list 2>&1

if ($ollamaList -match "llama3.2|mistral|phi3") {
    Write-Host "✓ Ollama models found!" -ForegroundColor Green
} else {
    Write-Host "⚠ No compatible models found!" -ForegroundColor Yellow
    Write-Host "  Downloading llama3.2 model (this will take several minutes)..." -ForegroundColor Gray
    
    try {
        ollama pull llama3.2
        Write-Host "✓ Model downloaded successfully!" -ForegroundColor Green
    } catch {
        Write-Host "✗ Failed to download model!" -ForegroundColor Red
        Write-Host "  Try running manually: ollama pull llama3.2" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the application, run:" -ForegroundColor Yellow
Write-Host "  streamlit run app.py" -ForegroundColor White
Write-Host ""
Write-Host "The app will open automatically in your web browser!" -ForegroundColor Gray
Write-Host ""

# Ask if user wants to start the app now
$response = Read-Host "Do you want to start the application now? (Y/N)"
if ($response -eq "Y" -or $response -eq "y") {
    Write-Host ""
    Write-Host "Starting UFDR Analysis Tool..." -ForegroundColor Green
    Write-Host "Press Ctrl+C to stop the application" -ForegroundColor Gray
    Write-Host ""
    streamlit run app.py
}
