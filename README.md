# Local AI Agent Model (LLaMA 3.2:1B)

A simple, local AI assistant powered by **Streamlit** for the frontend and **Ollama** running **LLaMA 3.2:1B** for the backend. This project allows you to chat with a powerful LLM running entirely on your local machine, ensuring privacy and speed without needing an internet connection for inference.

## 🏗️ Architecture

Here is how the components interact with each other:

```mermaid
graph TD
    User([User]) -->|Inputs Text| UI[Streamlit Frontend]
    UI -->|Sends Prompt| App[Python Application]
    App -->|Requests Generation| Ollama[Ollama Backend Server]
    
    subgraph Local Context
        Ollama -- Loads Model --> Model[LLaMA 3.2:1B Model]
        Model -- Inference --> Ollama
    end
    
    Ollama -->|Streams Response Token-by-Token| App
    App -->|Updates Display Real-time| UI
    UI -->|Shows Response| User
    
    style UI fill:#ff4b4b,stroke:#333,stroke-width:2px,color:white
    style Ollama fill:#333,stroke:#fff,stroke-width:2px,color:white
    style App fill:#3776ab,stroke:#333,stroke-width:2px,color:white
```

## 🚀 Prerequisites

Before running the project, make sure you have the following installed:

1.  **Python** (3.8 or higher): [Download Python](https://www.python.org/downloads/)
2.  **Ollama**: [Download Ollama](https://ollama.com/)

## 🛠️ Installation & Setup

### 1. Set up Ollama
After installing Ollama, you need to pull the specific model used in this project. Open your terminal (Command Prompt or PowerShell) and run:

```bash
ollama pull llama3.2:1b
```
*Note: This downloads the 1 billion parameter version of LLaMA 3.2, which is lightweight and fast.*

### 2. Install Python Dependencies
You need to install the required Python libraries. Open your terminal in this project folder and run:

```bash
pip install streamlit ollama
```

## ▶️ How to Run

There are two ways to start the application:

**Option 1: The Easy Way (Windows)**
1.  Double-click the `start.bat` file in this folder.
2.  This will automatically launch the application in your default web browser.

**Option 2: via Terminal**
1.  Open your terminal in this directory.
2.  Run the command:
    ```bash
    streamlit run "Local ai agent model llama.py"
    ```

## 💡 How It Works
1.  **Streamlit** creates the web interface where you type your question.
2.  The script sends your input to the **Ollama** service running locally on your computer.
3.  **Ollama** uses the **LLaMA 3.2:1B** model to generate a response.
4.  The response is streamed back to the Python script and displayed in real-time on your screen.

## 🤝 Troubleshooting
-   **"Connection refused"**: Make sure the Ollama application involves running in the background/system tray.
-   **"Model not found"**: Ensure you ran `ollama pull llama3.2:1b` successfully.
