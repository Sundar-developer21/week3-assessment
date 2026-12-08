
import tiktoken

# Four sample texts for token analysis
texts = {
    "Short": "AI helps people solve problems.",
    "Medium": "Machine learning uses data to identify patterns and make predictions.",
    "Long": "A customer support chatbot uses natural language processing, embeddings, and a language model to understand questions and provide relevant answers.",
    "Technical": "TF-IDF converts text into numerical features. Logistic Regression uses these features for supervised classification."
}

encoding = tiktoken.get_encoding("cl100k_base")

print("TOKEN COUNT ANALYSIS")
print("-" * 65)

for name, text in texts.items():
    tokens = encoding.encode(text)
    words = len(text.split())
    token_count = len(tokens)
    words_per_token = words / token_count if token_count else 0

    print(f"\nText: {name}")
    print(f"Words: {words}")
    print(f"Tokens: {token_count}")
    print(f"Words per token: {words_per_token:.2f}")


# Monthly API Cost Estimation

daily_chats = 300
input_tokens_per_chat = 1200
output_tokens_per_chat = 300
days_per_month = 30

# Previous exercise pricing assumptions
input_price_per_million = 1.0
output_price_per_million = 3.0

monthly_input_tokens = daily_chats * input_tokens_per_chat * days_per_month
monthly_output_tokens = daily_chats * output_tokens_per_chat * days_per_month

input_cost = (monthly_input_tokens / 1_000_000) * input_price_per_million
output_cost = (monthly_output_tokens / 1_000_000) * output_price_per_million

total_cost = input_cost + output_cost

print("\nMONTHLY API COST ESTIMATION")
print("-" * 65)
print("Monthly input tokens:", monthly_input_tokens)
print("Monthly output tokens:", monthly_output_tokens)
print(f"Input cost: ${input_cost:.2f}")
print(f"Output cost: ${output_cost:.2f}")
print(f"Total monthly cost: ${total_cost:.2f}")
print("Pricing: Previous exercise assumptions")
