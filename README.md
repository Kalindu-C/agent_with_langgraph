🌍 Agentic Travel Planner
The Agentic Travel Planner is an intelligent chatbot application built to assist users with various travel-related needs by leveraging multiple AI-powered tools.

🛠 Tech Stack & Architecture
LangGraph – used as the main library for building the agent-based chatbot.

FastAPI – implemented as backend endpoints to handle requests efficiently.

Streamlit – designed as the frontend interface for interactive user engagement.

✨ Features & Tools
Weather Tool – fetches real-time weather updates for any city.

Currency Converter Tool – provides accurate currency conversion rates for travelers.

Expense Calculator Tool – helps users track and manage their travel expenses.

Place Search Tool – allows users to find and explore places of interest at their travel destination.

Arithmetic Tool – performs basic arithmetic calculations for travelers.

⚙ Development Notes
Initially, a .env file was accidentally committed; it was removed from version control using:

bash
Copy
Edit
git rm --cached .env
git restore --staged .env
and committed again to secure sensitive information.

A setup.py file was created to allow installation of local packages into the environment, eliminating the need to manually specify paths during imports.

