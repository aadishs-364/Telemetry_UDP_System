import socket
import time
import json
import random

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

sequence_number = 0

print("Telemetry Client Started...")

while True:
    sequence_number += 1
    
    telemetry_data = {
        "seq": sequence_number,
        "timestamp": time.time(),
        "cpu_usage": random.randint(1, 100),
        "memory_usage": random.randint(100, 8000)
    }

    message = json.dumps(telemetry_data)

    sock.sendto(message.encode(), (SERVER_IP, SERVER_PORT))

    print(f"Sent Packet {sequence_number}")

    time.sleep(0.1)