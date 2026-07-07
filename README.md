# CodingMaster AI Code Reviewer

CodingMaster AI Code Reviewer is a Streamlit-based application that helps you analyze and improve Python code using Google Gemini. Upload a Python file, provide your Gemini API key, and receive AI-powered feedback including suggestions, improved code examples, complexity analysis, and learning resources.

## Features

- Upload Python source files for review
- Analyze code quality, structure, and logic
- Generate improvement suggestions
- Provide improved Python, Java, C, and C++ versions of the code
- Explain time and space complexity
- Suggest relevant learning resources
- Clean, interactive web UI built with Streamlit

## Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini API

## Prerequisites

- Python 3.10 or higher
- A Google Gemini API key

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd CodingMaster-AI-Code-Reviewer
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install streamlit langchain langchain-google-genai
   ```

## Usage

1. Run the app:
   ```bash
   streamlit run main.py
   ```

2. Open the local Streamlit URL shown in the terminal.

3. Enter your Gemini API key in the sidebar.

4. Upload a Python file and wait for the AI review to appear.

## Project Structure

- main.py: Streamlit app entry point
- prompts.py: Prompt template used for the AI review
- pyproject.toml: Project metadata and dependencies

## Notes

- The application currently accepts Python files with the .py extension.
- A valid Gemini API key is required to generate code reviews.

## License

This project is for educational and personal use.
