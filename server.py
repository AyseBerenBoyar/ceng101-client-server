import socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1',5000))
server.listen()
print("Sunucu bekleniyor...")
client, address = server.accept()
message = client.recv(1024).decode('utf-8')
print("Gelen mesaj:", message)
sayilar = [int(x)for x in message.split()]
toplam = sum(sayilar)
print("toplam:", toplam)
client.close()
server.close()
