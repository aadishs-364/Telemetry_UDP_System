import socket
import json
import time
from Analytics import Analytics

# Initialize analytics
analytics = Analytics()

# Server configuration
# Bind on all local interfaces so clients from other devices can send packets.
HOST = "0.0.0.0"
PORT = 9999

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

print("UDP Telemetry Server Started...")

last_print = time.time()

while True:
    try:
        # Receive data
        data, addr = sock.recvfrom(1024)

        # Decode packet
        packet = json.loads(data.decode())

        # Send data to analytics module
        analytics.process_packet(packet, addr)

        # Print stats every 5 seconds
        if time.time() - last_print > 5:
            analytics.print_stats()
            last_print = time.time()

    except Exception as e:
        print("Error:", e)