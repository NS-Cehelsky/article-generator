# article-generator

A command-line tool that generates SEO-optimized articles in Slovak using the Groq API and Llama 3.3 70B.

## What it does

- Prompts you for a topic and tone (informative, sales, or expert)
- Sends a structured request to the Groq API
- Returns a fully formatted Markdown article with a headline, intro, sections, and a call to action
- Saves the output to a timestamped `.md` file in an `articles/` folder

## Requirements

- Python 3.8+
- A Groq API key (free at console.groq.com)

## Setup

```
pip install groq
```

Set your API key:

```
set GROQ_API_KEY=your_key_here
```

## Usage

```
python article-generator.py
```

You will be prompted to enter a topic and select a tone. The generated article is saved to the `articles/` directory and a preview is shown in the terminal.

## Output

Articles are saved as `articles/YYYYMMDD_HHMMSS_topic.md`.

## Stack

- Python
- Groq API
- Llama 3.3 70B
