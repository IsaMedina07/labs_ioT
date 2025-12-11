import paho.mqtt.client as mqtt
import time

# Configuración del cliente
client = mqtt.Client()

# Conectarse al broker
client.connect("broker.hivemq.com", 1883, 60)

# Publicar un mensaje cada 5 segundos
while True:
    message = "Temperatura actual: 25.5°C"
    print(f"Publicando en 'temperatura/sensor1': {message}")
    client.publish("temperatura/sensor1", message)
    time.sleep(5)

client.disconnect()
