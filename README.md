# article-generator

A command-line tool that generates SEO-optimized articles in Slovak using the Groq API and Llama 3.3 70B.

## Why

Built to demonstrate practical AI API integration and automation — taking a raw language model and wrapping it into a useful, structured tool.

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
py -m pip install groq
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

## Sample output

Topic: `Solárne panely pre domácnosti` — tone: informative

---

# Solárne panely pre domácnosti: Oplatí sa investícia?

Záujem o solárne panely na Slovensku rastie každým rokom. Rastúce ceny energií a dostupnejšie technológie robia z vlastnej výroby elektriny reálnu možnosť pre bežné domácnosti. V tomto článku sa pozrieme na to, čo od inštalácie solárnych panelov očakávať.

## Ako solárne panely fungujú

Solárne panely premieňajú slnečné žiarenie na jednosmerný elektrický prúd pomocou fotovoltaických článkov. Striedač následne premení tento prúd na striedavý, ktorý môžete priamo využívať v domácnosti alebo odovzdávať do siete.

## Koľko ušetríte

Priemerná domácnosť na Slovensku spotrebuje okolo 3 500 kWh ročne. Systém s výkonom 5 kWp dokáže pokryť 60–80 % tejto spotreby, čo pri dnešných cenách elektriny predstavuje úsporu 700–1 000 € ročne.

## Návratnosť investície

Celková cena inštalácie sa pohybuje od 6 000 do 10 000 € v závislosti od výkonu a výrobcu. Pri priemernej úspore a dostupných dotáciách sa investícia vráti za 6–9 rokov. Panely majú životnosť 25–30 rokov.

## Záver

Solárne panely sú dnes jednou z najzmysluplnejších investícií pre majiteľov rodinných domov. Ak uvažujete o inštalácii, oslovte certifikovaného inštalatéra a požiadajte o bezplatnú analýzu spotreby.

---

## Stack

- Python
- Groq API
- Llama 3.3 70B
