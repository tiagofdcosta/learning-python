                    # USAR API de GPT-4o de OpenAI
        # https://platform.openai.com/docs/api-reference/making-requests

OPENAI_KEY = "sk-XXXXXXXX"

import requests
import json

def call_openai_gpt(api_key, prompt):
  url = "https://api.openai.com/v1/chat/completions"
  headers = {
    "Content-Type": "application/json",                         # Informa API que o pedido esta em JSON
    "Authorization": f"Bearer {api_key}"                        # Envia chave API key para autenticar pedido
  }
  data = {                                                      # Modelo do GPT a usar
    "model": "gpt-4o-mini",
    "messages": [{"role": "user", "content": prompt}]
  }

  response = requests.post(url, json=data, headers=headers)
  return response.json()

api_response = call_openai_gpt(OPENAI_KEY, "Escreve um breve poema sobre programaçao")

# print(json.dumps(api_response, indent=2))

print(api_response["choices"][0]["message"]["content"])



