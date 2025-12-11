import paho.mqtt.client as mqtt


# Funciones de callback
def on_connect(client, userdata, flags, rc):
    print(f"Conectado con código de resultado: {rc}")
    # Nos suscribimos al tema una vez conectados
    client.subscribe("temperatura/sensor1")


def on_message(client, userdata, msg):
    print(f"Mensaje recibido del tema '{msg.topic}': {msg.payload.decode()}")


# Configuración del cliente MQTT
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Conectar al broker (usando el servidor público de Eclipse como ejemplo)
client.connect("broker.hivemq.com", 1883, 60)

# Bucle infinito para escuchar mensajes
client.loop_forever()
