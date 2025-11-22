# 🔥 Roast My Code

A CLI linter that doesn't just find errors—it roasts your code in hilarious personas!

## What is this?

Instead of boring error messages like "Missing semicolon at line 12," you get:

> "Bro, you forgot the semicolon again. It's giving spaghetti code energy. 💀 Fix it or I'm deleting the repo."

## Features

- 🤖 **AI-Powered Roasts**: Uses Gemini AI to generate persona-based critiques
- 🎭 **Multiple Personas**: Choose from Disappointed Senior Dev, Gen Z Hacker, or Medieval Knight
- 🔍 **Real Linting**: Runs pylint to find actual code issues
- 🎨 **Beautiful Output**: Rich terminal formatting with colors

## Installation

1. Clone this repo
2. Create a virtual environment:
   ```bash
   python -m venv .venv_new
   .venv_new\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install typer rich google-generativeai pylint python-dotenv grpcio
   ```
4. Add your Gemini API key to `.env`:
   ```
   GEMINI_API_KEY=your_key_here
   ```

## Usage

```bash
python roast.py <file_path> --persona "<persona_name>"
```

### Available Personas

- **Disappointed Senior Dev**: Passive-aggressive wisdom from someone who's seen it all
- **Gen Z Hacker**: Internet slang, emojis, and brutal honesty
- **Medieval Knight**: Shakespearean language treating bugs as demons to slay

### Example

```bash
python roast.py bad_code.py --persona "Gen Z Hacker"
```

## How It Works

1. Runs `pylint` on your code to find technical errors
2. Feeds the errors + code snippet to Gemini AI
3. AI generates a roast in the selected persona
4. Displays the roast in beautiful terminal formatting

## Why This Exists

Debugging is tedious. This makes it fun. By gamifying code review, developers are more likely to:
- Actually read error messages
- Remember coding standards
- Enjoy the process of improving their code

## License

Do whatever you want with this. Just don't blame me if your feelings get hurt. 😎
