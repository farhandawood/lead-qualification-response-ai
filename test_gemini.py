
from integrations.gemini_client import generate_text

response = generate_text(
    "Explain lead qualification in one simple sentence."
)

print("Gemini response:")
print(response)
