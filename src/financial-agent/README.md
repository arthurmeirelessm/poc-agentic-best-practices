# Financial Agent

Projeto mínimo para testar:

- Main Graph com estado genérico.
- Finance Graph com estado especializado.
- Short-circuit para saudações.
- Router e planner usando Amazon Bedrock.
- RAG e API de mercado mockados.
- Execução sequencial, sem paralelismo.
- Contexto reduzido por domínio.

## Preparação

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Configure as variáveis:

```bash
export AWS_REGION=us-east-1
export BEDROCK_MODEL_ID=us.anthropic.claude-3-5-haiku-20241022-v1:0
```

Garanta que suas credenciais AWS estejam disponíveis pelo AWS CLI,
variáveis de ambiente, profile ou role da instância.

## Executar

```bash
python app.py
```

## Exemplos

- `oi`
- `o que é CDI?`
- `qual a cotação da PETR4?`
- `PETR4 faz sentido para uma carteira moderada?`

Os dados de RAG e mercado são simulados.
