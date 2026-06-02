import pika
import json
import time

def processar_pedido(canal, metodo, propriedades, body):
    pedido = json.loads(body)
    print(f"\n[Cozinha] 🍳 Novo pedido recebido:")
    print(f"          Pedido #{pedido['pedido_id']} — {pedido['item']} (Mesa {pedido['mesa']})")
    print(f"[Cozinha] ⏳ Preparando...")
    time.sleep(2)  # simula tempo de preparo
    print(f"[Cozinha] ✅ Pedido #{pedido['pedido_id']} pronto!")

    # Confirma processamento (remove da fila)
    canal.basic_ack(delivery_tag=metodo.delivery_tag)

def main():
    conexao = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost", port=5672)
    )
    canal = conexao.channel()

    canal.queue_declare(queue="fila_cozinha", durable=True)

    # Processa 1 mensagem por vez (não sobrecarrega a cozinha)
    canal.basic_qos(prefetch_count=1)
    canal.basic_consume(queue="fila_cozinha", on_message_callback=processar_pedido)

    print("[Cozinha] 🟢 Aguardando pedidos... (Ctrl+C para sair)\n")
    canal.start_consuming()

if __name__ == "__main__":
    main()
