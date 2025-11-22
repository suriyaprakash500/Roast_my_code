import subprocess
import json
import sys
import os
from typing import List, Dict, Any
import google.generativeai as genai
from dotenv import load_dotenv
from personas import PERSONAS

# Configure Gemini API
script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, '.env')
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print(f"Error: GEMINI_API_KEY not found in .env file")
    sys.exit(1)

genai.configure(api_key=API_KEY)

def run_linter(file_path: str) -> List[Dict[str, Any]]:
    """
    Runs pylint on the given file and returns a list of errors.
    """
    try:
        # Run pylint with JSON output using python -m to ensure we use the venv's pylint
        result = subprocess.run(
            [sys.executable, "-m", "pylint", file_path, "--output-format=json"],
            capture_output=True,
            text=True,
            check=False # Pylint returns non-zero exit code on errors, so we don't check
        )
        
        if not result.stdout:
            return []
            
        return json.loads(result.stdout)
    except FileNotFoundError:
        print("Error: pylint not found. Please install it.")
        sys.exit(1)
    except json.JSONDecodeError:
        # If pylint output isn't valid JSON (e.g. crash or plain text), return empty or handle
        return []

def generate_roast(file_path: str, errors: List[Dict[str, Any]], persona_name: str) -> str:
    """
    Generates a roast using Gemini based on the code and errors.
    """
    
    # Read the code
    try:
        with open(file_path, "r") as f:
            code_content = f.read()
    except FileNotFoundError:
        return f"Error: File {file_path} not found."

    if not errors:
        return "The code... it's actually perfect? I have nothing to say. (Or maybe pylint is broken)."

    # Prepare the prompt
    system_prompt = PERSONAS.get(persona_name, PERSONAS["Disappointed Senior Dev"])
    
    error_summary = "\n".join([
        f"Line {e['line']}: {e['message']} ({e['symbol']})"
        for e in errors
    ])

    user_prompt = f"""
    You are acting as the following persona:
    {system_prompt}

    Here is the code snippet:
    ```python
    {code_content}
    ```

    Here are the linter errors found:
    {error_summary}

    Roast this code based on the errors. Be specific about the lines and mistakes. 
    Keep it short (under 150 words) and stay in character.
    """

    try:
        # Using Gemini 2.5 Flash Lite
        model = genai.GenerativeModel('models/gemini-2.5-flash-lite')
        response = model.generate_content(user_prompt)
        return response.text
    except Exception as e:
        return f"Error connecting to Gemini: {str(e)}."
