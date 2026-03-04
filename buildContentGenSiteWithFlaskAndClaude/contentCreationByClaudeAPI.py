import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

effectivePrompts = [
    "A poem about the sea",
    "A detailed article on climate change",
    "A humorous blog post about cats",
    "A technical guide on setting up a web server",
]

for prompt in effectivePrompts:
    response = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=500,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ]
    )

generated_content = response.content
print(generated_content)

# implementing style and tone modifiers in code
style_tone_prompts = [
    "A motivational speech, inspiring tone",
    "A news article, formal tone",
    "A children's story, playful tone",
    "A product review, critical tone"
]

for prompt in style_tone_prompts:
    response2 = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=800,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

generated_content2 = response2.content
print(generated_content2)

# implementing contextual modifiers in code
context_modifiers = [
    "A historical analysis of the renaissance, academic context",
    "A futuristic vision of technology, speculative context",
    "A personal diary entry, intimate context",
    "A travel guide to Paris, informative context",
]

for context_prompt in context_modifiers:
    response3 = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=1000,
        messages = [
            {
                "role": "user",
                "content": context_prompt
            }
        ]
    )

generated_content3 = response3.content
print(generated_content3)

