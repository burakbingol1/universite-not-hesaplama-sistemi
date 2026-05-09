#1. Vize, 2. Vize ve Final Notları Girilir
vize_1= float(input("1.Vize Notunu Giriniz"))
vize_2= float(input("2.Vize Notunu Giriniz"))
final= float(input("Final Notunu Giriniz"))

#Vize notlarının ½40'ı, Ortalaması ve  Final Notunun %60'ı Alınır. Dönem Notu Hesaplanır
vize_ortalama = (vize_1 + vize_2) / 2
donem_notu = (vize_ortalama * 0.40) + (final * 0.60)
if donem_notu >= 50:
    print(f"Notunuz: {donem_notu} TEBRİKLER, SINAVI GEÇTİNİZ!")
else: print(f"Notunuz: {donem_notu} SINAVI GEÇEMEDİNİZ.")
