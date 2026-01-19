

# Simula a extração de dados (substituindo o GET da API)
users = [
    {'id': 1, 'name': 'Carlos', 'news': []},
    {'id': 2, 'name': 'Renata', 'news': []},
    {'id': 3, 'name': 'Fabio', 'news': []},
    {'id': 4, 'name': 'Maria', 'news': []},
    {'id': 5, 'name': 'João', 'news': []}
]

# Documentação Oficial da API OpenAI: https://platform.openai.com/docs/api-reference/introduction
# Informações sobre o Período Gratuito: https://help.openai.com/en/articles/4936830

# Para gerar uma API Key:
# 1. Crie uma conta na OpenAI
# 2. Acesse a seção "API Keys"
# 3. Clique em "Create API Key"
# Link direto: https://platform.openai.com/account/api-keys

# Substitua o texto TODO por sua API Key da OpenAI, ela será salva como uma variável de ambiente.
openai_api_key = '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'

import openai

openai.api_key = openai_api_key

def generate_ai_news(user):
  completion = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
      {
          "role": "system",
          "content": "Você é um especialista em markting bancário."
      },
      {
          "role": "user",
          "content": f"Crie uma mensagem para {user['name']} sobre a importância dos investimentos (máximo de 100 caracteres)"
      }
    ]
  )
  return completion.choices[0].message.content.strip('\"')

for user in users:
  news = generate_ai_news(user)
  print(news)
  user['news'].append({
      "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
      "description": news
  })


def update_user(user):
  response = requests.put(f"{sdw2023_api_url}/users/{user['id']}", json=user)
  return True if response.status_code == 200 else False

for user in users:
  success = update_user(user)
  print(f"User {user['name']} updated? {success}!")