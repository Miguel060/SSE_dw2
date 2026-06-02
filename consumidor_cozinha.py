const http = require("http");
const fs = require("fs");
const path = require("path");

// Estado dos votos
const votos = { "😂": 0, "❤️": 0, "🔥": 0, "👍": 0, "😮": 0 };

// Lista de clientes SSE conectados
const clientes = [];

function enviarParaTodos() {
  const dados = `data: ${JSON.stringify(votos)}\n\n`;
  clientes.forEach((res) => res.write(dados));
}

const server = http.createServer((req, res) => {
  // Rota SSE — cliente se conecta aqui para receber atualizações
  if (req.url === "/eventos") {
    res.writeHead(200, {
      "Content-Type": "text/event-stream",
      "Cache-Control": "no-cache",
      Connection: "keep-alive",
      "Access-Control-Allow-Origin": "*",
    });

    // Envia estado atual imediatamente
    res.write(`data: ${JSON.stringify(votos)}\n\n`);
    clientes.push(res);

    // Remove cliente ao desconectar
    req.on("close", () => {
      const i = clientes.indexOf(res);
      if (i !== -1) clientes.splice(i, 1);
      console.log(`Cliente desconectado. Total: ${clientes.length}`);
    });

    console.log(`Novo cliente conectado. Total: ${clientes.length}`);
    return;
  }

  // Rota para registrar voto
  if (req.url.startsWith("/votar/") && req.method === "POST") {
    const emoji = decodeURIComponent(req.url.replace("/votar/", ""));
    if (votos[emoji] !== undefined) {
      votos[emoji]++;
      console.log(`Voto recebido: ${emoji} → total: ${votos[emoji]}`);
      enviarParaTodos();
      res.writeHead(200, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ ok: true, votos }));
    } else {
      res.writeHead(400);
      res.end("Emoji inválido");
    }
    return;
  }

  // Serve o index.html
  if (req.url === "/" || req.url === "/index.html") {
    const arquivo = path.join(__dirname, "index.html");
    fs.readFile(arquivo, (err, data) => {
      if (err) {
        res.writeHead(404);
        res.end("Arquivo não encontrado");
        return;
      }
      res.writeHead(200, { "Content-Type": "text/html" });
      res.end(data);
    });
    return;
  }

  res.writeHead(404);
  res.end("Não encontrado");
});

const PORTA = 3000;
server.listen(PORTA, () => {
  console.log(`Servidor rodando em http://localhost:${PORTA}`);
});
