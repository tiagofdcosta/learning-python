                    # USAR A API de DEEPSEEK

DEEPSEEK_API_KEY = "XXXX"

import requests
import json

def call_deepseek(api_key, prompt):
  url = "https://api.deepseek.com/chat/completions"
  headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
  }
  data = {
    "model": "deepseek-chat",
    "messages": [{"role": "user", "content": prompt}]
  }

  response = requests.post(url, json=data, headers=headers)
  print(response.json())
  return response.json()

api_response = call_deepseek(DEEPSEEK_API_KEY, "Escreve um breve poema sobre programaçao")

# print(json.dumps(api_response, indent=2))

print(api_response["choices"][0]["message"]["content"])
