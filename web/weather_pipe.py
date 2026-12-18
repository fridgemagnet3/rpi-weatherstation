#!/usr/bin/python3
import socket
import shutil
import sys
import os

# receive XML encoded weather data from UDP
# and write atomically to specified location

if len(sys.argv)<2:
    print("Usage: weather_pipe <dst>")
    exit(-1)

dst_path = os.path.join(sys.argv[1],"weather.xml")

# open socket for receiving datagrams
sfd = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
listen_address = ('0.0.0.0',53000)
sfd.bind(listen_address)

# loop indefinately
while True:
    try:
        packet, address = sfd.recvfrom(8192)
        packet = str(packet,"utf-8")
        fd = open("/tmp/weather.xml","w")
        fd.write(packet)
        fd.close()
        shutil.move("/tmp/weather.xml",dst_path)
    except socket.error:
        continue
