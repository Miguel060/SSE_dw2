# Tarefa 1 — Votação de Emojis em Tempo Real (SSE)

Aplicação que demonstra **Server-Sent Events (SSE)**: o servidor mantém uma conexão aberta e empurra atualizações ao cliente automaticamente, sem polling.

## Como funciona

```
Cliente (browser)  ──POST /votar/emoji──►  Servidor Node.js
                   ◄──SSE /eventos──────   (atualiza todos os clientes)
```

1. O browser abre uma conexão SSE persistente com `/eventos`
2. Ao clicar num emoji, envia um POST para `/votar/:emoji`
3. O servidor incrementa o voto e transmite o novo estado para **todos** os clientes conectados via SSE
4. Múltiplas abas/janelas veem os votos atualizarem em tempo real

## Pré-requisitos

- Node.js 14+

## Como rodar

```bash
cd tarefa1-sse
node server.js
```

Acesse: [http://localhost:3000](http://localhost:3000)

Abra em duas abas para ver a sincronização em tempo real.

## Estrutura

```
tarefa1-sse/
├── server.js    # Servidor HTTP + lógica SSE
├── index.html   # Interface do cliente
└── package.json
```

## Rotas da API

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Página HTML |
| GET | `/eventos` | Stream SSE (conexão persistente) |
| POST | `/votar/:emoji` | Registra um voto |
