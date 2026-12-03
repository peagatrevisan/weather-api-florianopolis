# Weather API · Florianópolis

Script em Python que consulta a [Weather API](https://www.weatherapi.com/) e mostra, em tempo real, a temperatura, a condição do tempo e a data/hora local de Florianópolis.

## Como rodar

```bash
pip install requests
export WEATHER_API_KEY="sua_chave"   # no Windows (PowerShell): $env:WEATHER_API_KEY="sua_chave"
python API_temperatura.py
```

## Exemplo de saída

```
23.3
Parcialmente nublado
2026-02-08 20:14
```

## O que o script faz

1. Monta a requisição para o endpoint `current.json` com a cidade e o idioma (`pt`).
2. Faz o `GET` com `requests` e confere o `status_code`.
3. Lê o JSON de resposta e extrai `temp_c`, `condition.text` e `localtime`.

A chave da API fica fora do código, numa variável de ambiente.

Autor: **Pedro Henrique Trevisan** · [LinkedIn](https://www.linkedin.com/in/pedro-henrique-trevisan)
