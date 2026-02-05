@echo off
echo Starting Local AI Agent...
echo Ensure you have installed 'streamlit' and 'ollama' Python packages.
echo Ensure Ollama application is running and you have pulled 'llama3.2:1b'.

streamlit run "Local ai agent model llama.py"

pause
