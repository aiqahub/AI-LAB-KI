import os
from dotenv import load_dotenv
from openai import OpenAI
import anthropic

load_dotenv()

test_prompt = "What is the point of using nosql databases in engineering systems in under 3 sentences"


# --- 1. OPENAI (GPT-4, GPT-3.5) ---
def query_openai(prompt):
    """
    Connects to OpenAI's official API.
    """
    print(f"\n--- Querying OpenAI (gpt-4o-mini) ---")

    client = OpenAI(api_key=os.environ.get('OPENAI_APIKEY'))

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"OpenAI Error: {e}"

# # --- 2. ANTHROPIC (Claude 3.5 Sonnet, Opus) ---
# def query_anthropic(prompt):
#     """
#     Connects to Anthropic's official API.
#     Note: Uses 'max_tokens' instead of 'max_completion_tokens' typically.
#     """
#     print(f"\n--- Querying Anthropic (Claude Haiku 4.5) ---")

#     client = anthropic.Anthropic(api_key=os.environ.get('CLAUDE_APIKEY'))

#     try:
#         message = client.messages.create(
#             model="claude-haiku-4-5",
#             max_tokens=1024,
#             messages=[
#                 {"role": "user", "content": prompt}
#             ]
#         )
#         # Anthropic response structure is different from OpenAI
#         return message.content[0].text
#     except Exception as e:
#         return f"Anthropic Error: {e}"


# --- 3. GOOGLE (Gemini 2.5 Pro/Flash) ---
# def query_gemini(prompt):
#     """
#     Connects to Google's Generative AI API.
#     """
#     print(f"\n--- Querying Google (Gemini 2.5 Flash) ---")

#     try:
#         genai.configure(api_key=userdata.get('GEMINI_APIKEY'))
#         model = genai.GenerativeModel('gemini-2.5-flash')

#         response = model.generate_content(prompt)
#         return response.text
#     except Exception as e:
#         return f"Gemini Error: {e}"

# def query_openrouter(prompt, model_name="meta-llama/llama-3.1-70b-instruct"):
#     """
#     Connects to OpenRouter.

#     CRITICAL CONCEPT: OpenRouter uses the OpenAI Client library!
#     We just change the 'base_url' to OpenRouter's endpoint.
#     This allows us to access Claude, Llama, Mistral, etc., using OpenAI-style code.
#     """
#     print(f"\n--- Querying OpenRouter ({model_name}) ---")

#     # We use the standard OpenAI library, but point it to OpenRouter
#     client = OpenAI(
#         base_url="https://openrouter.ai/api/v1",
#         api_key=userdata.get('OPENROUTER_APIKEY'),
#     )

#     try:
#         response = client.chat.completions.create(
#             # OpenRouter requires the 'provider/model-name' format
#             model=model_name,
#             messages=[
#                 {"role": "user", "content": prompt}
#             ]
#         )
#         return response.choices[0].message.content
#     except Exception as e:
#         return f"OpenRouter Error: {e}"

# 1. Test OpenAI
print(query_openai(test_prompt))

# 2. Test Anthropic
# print(query_anthropic(test_prompt))

# 3. Test Gemini
# print(query_gemini(test_prompt))

# print(query_openrouter(test_prompt, model_name="x-ai/grok-4-fast"))