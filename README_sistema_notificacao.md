# Sistema de Notificação

Projeto acadêmico em Python que demonstra dois padrões de projeto:

- **Factory Method (criacional):** delega a criação dos notificadores às fábricas concretas.
- **Strategy (comportamental):** permite escolher a forma de processamento da notificação.

## Canais simulados
- E-mail
- SMS
- Push

## Estratégias
- Envio imediato
- Envio com registro

## Como executar
1. Instale o Python 3.
2. Abra a pasta do projeto no terminal.
3. Execute:

```bash
python sistema_notificacao.py
```

> Os envios são simulados no terminal. O projeto não se conecta a servidores reais de e-mail, SMS ou Push.
