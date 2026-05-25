import os
import datetime
from groq import Groq

# --- Nastavenia ---
MODEL = "llama-3.3-70b-versatile"
OUTPUT_DIR = "articles"

SYSTEM_PROMPT = """Si profesionálny copywriter a SEO špecialista.
Píšeš kvalitné, informatívne články v slovenčine.
Každý článok musí mať:
- Pútavý nadpis (H1)
- Krátky úvod (2-3 vety)
- 3-4 sekcie s podnadpismi (H2)
- Záver s výzvou na akciu
- Celkovo 400-600 slov

Formátuj výstup v Markdown."""

def generate_article(client: Groq, topic: str, tone: str = "informatívny") -> str:
    prompt = f"""Napíš článok na tému: "{topic}"
Tón článku: {tone}
Jazyk: slovenčina"""

    print(f"\nGenerujem článok na tému: {topic}...")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=1500,
    )

    return response.choices[0].message.content

def save_article(content: str, topic: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "-")[:40]
    filename = f"{OUTPUT_DIR}/{timestamp}_{safe_topic}.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return filename

def main():
    print("=" * 50)
    print("   AI Article Generator — Groq + Llama 3.3")
    print("=" * 50)

    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("\nChyba: GROQ_API_KEY nie je nastaveny.")
        print("Nastav ho prikazom: set GROQ_API_KEY=tvoj_kluc")
        return

    client = Groq(api_key=api_key)

    topic = input("\nZadaj temu clanku: ").strip()
    if not topic:
        print("Tema nesmi byt prazdna.")
        return

    print("\nTon clanku:")
    print("  1. informativny (default)")
    print("  2. predajny")
    print("  3. odborny")
    tone_choice = input("Vyber (1-3, alebo Enter pre default): ").strip()

    tones = {"1": "informatívny", "2": "predajný", "3": "odborný"}
    tone = tones.get(tone_choice, "informatívny")

    try:
        article = generate_article(client, topic, tone)
    except Exception as e:
        print(f"\nChyba pri generovani clanku: {e}")
        return

    filename = save_article(article, topic)

    print(f"\nClanok vygenerovany a ulozeny do: {filename}")
    print("\n--- NAHLED ---\n")
    print(article[:500] + "..." if len(article) > 500 else article)
    print("\n--------------")
    print(f"\nCely clanok najdes v subore: {filename}")

if __name__ == "__main__":
    main()
