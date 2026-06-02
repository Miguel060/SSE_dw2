# Tarefa 2 — Restaurante Digital (RabbitMQ)

Sistema de mensageria para gerenciar pedidos de um restaurante usando **RabbitMQ** com duas filas independentes.

## Arquitetura

```
App do Cliente (Produtor)
        │
        ├──► fila_cozinha   ──► Consumidor Cozinha   (prepara o pedido)
        │
        └──► fila_pagamento ──► Consumidor Pagamento  (processa cobrança)
```

Cada pedido é publicado nas **duas filas simultaneamente**. Os consumidores são independentes — um pode estar desligado sem afetar o outro.

## Pré-requisitos

- Docker e Docker Compose
- Python 3.8+

## Como rodar

### 1. Suba o RabbitMQ com Docker

```bash
cd tarefa2-rabbitmq
docker-compose up -d
```

Aguarde ~10 segundos até o RabbitMQ inicializar.  
Painel web: [http://localhost:15672](http://localhost:15672) (usuário: `guest` / senha: `guest`)

### 2. Instale a dependência Python

```bash
pip install -r requirements.txt
```

### 3. Abra 3 terminais

**Terminal 1 — Consumidor Cozinha:**
```bash
python consumidor-cozinha/consumidor_cozinha.py
```

**Terminal 2 — Consumidor Pagamento:**
```bash
python consumidor-pagamento/consumidor_pagamento.py
```

**Terminal 3 — Produtor:**
```bash
python produtor/produtor.py
```

## Teste de Desacoplamento

1. **Desligue** um dos consumidores (Ctrl+C)
2. Rode o produtor — ele envia 5 pedidos normalmente
3. Abra o painel [http://localhost:15672](http://localhost:15672) → **Queues** → veja as mensagens acumuladas
4. **Ligue** o consumidor novamente — ele processa todas em sequência

## Estrutura

```
tarefa2-rabbitmq/
├── docker-compose.yml
├── requirements.txt
├── produtor/
│   └── produtor.py              # Envia pedidos para as 2 filas
├── consumidor-cozinha/
│   └── consumidor_cozinha.py    # Simula preparo (2s por pedido)
└── consumidor-pagamento/
    └── consumidor_pagamento.py  # Simula cobrança (1s por pedido)
```

## Parar tudo

```bash
docker-compose down
```
