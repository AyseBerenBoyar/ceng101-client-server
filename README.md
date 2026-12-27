Ayşe Beren Boyar/250444016
Programı çalıştırmak için önce iki terminal penceresi açıp, ilkiyle python server.py komutuyla sunucu başlatılır.
Ardından ikincisiyle python client.py komutunu çalıştırarak istemci devreye alınır.

Bind sunucuyu belirli bir IP adresi ve portla eşleştirir.
Listen bu portta gelen bağlantıları dinler.
Accept gelen bağlantıyı kabul eder ve istemciyle iletişimi başlatır.

Sunucu çalışmıyorken bağlanmaya çalıştığımda istemci "Connection Refused" hatası veriyor.

Sunucu bir istemciyle konuşurken ikincisi kabul edilmek için sırada bekler.İlk istemcinin işlemi bitip sunucu tekrar yeni bağlantı kabul edene kadar ikinci istemci 
askıda kalır.
