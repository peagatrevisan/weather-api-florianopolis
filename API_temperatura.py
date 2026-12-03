import os
import pprint
import requests

api_key = os.environ.get("WEATHER_API_KEY")  # crie a chave grátis em weatherapi.com
link_api = "https://api.weatherapi.com/v1/current.json"
parametros = {
    "key": api_key,
    "q":"Florianópolis",
    "lang": "pt"
}

resposta = requests.get(link_api, params=parametros)

if resposta.status_code == 200:
    dados_requisicao = resposta.json()
    pprint.pprint(dados_requisicao)
    temperatura = dados_requisicao["current"]["temp_c"]
    descricao = dados_requisicao["current"]["condition"]["text"]
    data_e_hora = dados_requisicao["location"]["localtime"]
    print(temperatura)
    print(descricao)
    print(data_e_hora)
else:
    print("Erro na requisição:", resposta.status_code, resposta.text)
