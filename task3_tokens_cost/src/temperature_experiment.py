
import os
import csv
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

prompt = """
Write a short 2-sentence welcome message for a customer
support chatbot. Use friendly and helpful wording.
"""

results = []

for temperature in [0.0, 1.0]:
    print(f"\nTEMPERATURE: {temperature}")
    print("-" * 60)

    for run in range(1, 6):
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature
            )
        )

        answer = response.text or "No text returned"

        results.append({
            "temperature": temperature,
            "run": run,
            "response": answer
        })

        print(f"\nRun {run}:")
        print(answer)

# Save experiment results
output_file = os.path.join(
    os.path.dirname(__file__),
    "..",
    "reports",
    "temperature_results.csv"
)

os.makedirs(os.path.dirname(output_file), exist_ok=True)

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["temperature", "run", "response"]
    )
    writer.writeheader()
    writer.writerows(results)

print("\nResults saved to reports/temperature_results.csv")
