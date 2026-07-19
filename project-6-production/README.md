# Project 6: Productionizing the Agent (UI & Docker)

In the real world, command-line scripts aren't enough. You need to give your AI applications a user interface (UI) and package them so they can be deployed to the cloud.

This project takes the Agent from Project 4 and adds two critical pieces of production infrastructure:
1. **Streamlit:** A powerful Python library for rapidly building web UIs for data and AI apps.
2. **Docker:** Containerizes the application so it runs exactly the same on your computer, your coworker's computer, or a server in the cloud (like AWS or Google Cloud).

## Running Locally (without Docker)

If you just want to see the UI quickly:

1. **Setup:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-6-production
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Add your API Key to `.env`.**

3. **Run Streamlit:**
   ```bash
   streamlit run app.py
   ```
   This will automatically open a beautiful Chat UI in your web browser!

## Running with Docker (Production Ready)

If you have Docker Desktop installed, you can build and run this as a container. This is exactly how you would deploy this app to a cloud hosting provider.

1. **Build the Docker Image:**
   ```bash
   docker build -t ai-agent-app .
   ```

2. **Run the Docker Container:**
   *(We pass the `.env` file so the container has access to your API key, and we map port 8501 so you can access it).*
   ```bash
   docker run -p 8501:8501 --env-file .env ai-agent-app
   ```

3. Open your browser and go to `http://localhost:8501`
