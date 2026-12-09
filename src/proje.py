#Sürümü:Python 3.14.7

#---------------------------------------------------------------------

#    2.GRUP: Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap) Kodu 

#---------------------------------------------------------------------

def renk_al():                                      #burada bir fonksiyon açtım bunu açmak zorunda değildim lakin hem işimi kolaylaştırıcak hem daha düzenli ve tertipli gözükeceğini düşündüm bu yüzden bu fonksiyonu buraya yazdım
    while True:                                     #burada amac girilen renk degerini 0 - 255 arasında olmasını sağlamak (0 ve 255 dahil)
       
        try:                                                              #buradaki try ve aşağıdaki except ValueError kısımları bu yer dahil toplamda 3 yerde kullanıldı bunların hepsinin amaçı aynı hepsi eğer sayı yerine harf girilirse onu direk hata vermek yerine tekrardan sorması için tasarlandı 
            deger = int(input("renk degerini giriniz(0-255):"))

            if 0 <= deger <= 255:
               return deger

            print("hatali deger bir daha deneyiniz")
        
        
        except ValueError:
          print("sayi giriniz")

def boyut_al():                                      #buradada fonksiyon açmak zorunda değildim ama yukarıdaki sebepten açtım
    while True:                                      #burada ise kullanıcıdan girilen görselin boyutunu öğrencez ve girilmemesi gereken bir değer girerse onu yeniden değer girdimek için başa alıcaz boyutları sıfır veya sıfırdan küçük olması imkansız olduğu böyle bir şey yaptık 
        try:
       
          boyut = int(input("boyutu giriniz(1 - 1000):"))

          if 0 < boyut <= 1000: 
              return boyut

          print("boyut 1 ile 1000 arasinda olmalidir")

        except ValueError:
            print("sayi giriniz")



print("====PIXEL ART GENERATOR====") #ilk önce bi başlık verip hangi görseli seçeceğini öğreniyoruz
print("1 - Santrac Tahtasi")
print("2 - Renkli Bayrak")
print("3 - Gradyan")



while True:
    try:    
    
        secim = int(input("desen seçiniz: "))                    #burada amac kullanıcının bir desen seçtirmek
    
    
        if secim in (1,2,3):
    
           break
    
        print("seciminiz gecersizdir,var olan sayilardan birini seciniz")

    except ValueError: 
        print("sayi giriniz")


match secim:                                             #burada ilk önce if else yapmayı düşündüm sonra kodu sadeleştirmek amacı ile match-case e döndüm 


  case 1:                                                #kullanıcı 1 e basınca santrac tahtasını 2 ye basınca reknli bayrağı 3 e basınca gradyan ı secicek eğer harici bir şey basarsada seciminiz geçersiz mesajı yazıcak ve tekrar denemesini isteyecek 
   
      print("Santrac Tahtasini sectiniz")
      print("ilk girdiginiz deger kirmizi sonraki yesil sonraki mavidir")
      r1 = renk_al()                                                          #burada amac rengi kullanıcının belirlemesi ilk girdiği kırmızının tonunu ayarlıyor 2. girdiği ise yeşili sonuncusu ise mavinin renk tonunu ayarlıyor böylece ortaya bir renk çıkıyor tabi belirlediği sayılar 255 ve 0 arasında olmalı 
      g1 = renk_al()                                                          #kırmızının ingilizcesi red olduğu için r1 yeşilin ingilizcesi green olduğu için g1 mavinin ingilizcesi blue olduğu için b1 yazdık
      b1 = renk_al()       
      renk1 = (r1,g1,b1)
      r2 = renk_al()
      g2 = renk_al()
      b2 = renk_al()
      renk2 = (r2,g2,b2)
  

  
  case 2:
   
       print("Renkli Bayrak sectiniz")
       print("ilk girdiginiz deger kirmizi sonraki yesil sonraki mavidir")
       r1 = renk_al()                                                          
       g1 = renk_al()                                                          
       b1 = renk_al()       
       renk1 = (r1,g1,b1)
       r2 = renk_al()
       g2 = renk_al()
       b2 = renk_al()
       renk2 = (r2,g2,b2)
       r3 = renk_al()                                                          
       g3 = renk_al()                                                          
       b3 = renk_al()       
       renk3 = (r3,g3,b3)
  
  
  
  
  
  case 3:
    
       print("Gradyan sectiniz")
       print("ilk girdiginiz deger kirmizi sonraki yesil sonraki mavidir")
       r1 = renk_al()                                                          
       g1 = renk_al()                                                          
       b1 = renk_al()       
       renk1 = (r1,g1,b1)
       r2 = renk_al()
       g2 = renk_al()
       b2 = renk_al()
       renk2 = (r2,g2,b2)








genislik = boyut_al()     # burada kullanıcı için şeklin satır ve sutünunun ölçülerini alıyoruz
yukseklik = boyut_al()





dosya = open("resim.ppm","w")                                 #bir dosya açtık

dosya.write("P3\n")                                           #bunu yazmaktaki amac dosyanın ppm formatında ve metin tabanlı olduğunu göstermektir
dosya.write(str(genislik) + " " + str(yukseklik)+ "\n" )      #burada dosyanın boyutunu belirtmek için yapılmıştır burada str yazmamızın sebebi ise yukseklik ve genislik değerlerini integer sayı olarak tanımladık lakin dosya doğrudan sayı değil string kabul edilir
dosya.write("255\n")                                          #buradaki amaç ise renklerin maks değerini belirtmek için kullanılır zaten o yüzden yukarıda renk değeri alırken 0 iel 255 arasında aldık 







match secim:                                           
    case 1:
      for y in range(yukseklik):
         for x in range(genislik):
            if ((x // 10) + (y // 10)) % 2 == 0:                                                                       #buradaki amaç (y bizim yüksekliği (sütunu) x ise bizim genişliği (satırı) temsil ediyor bizde santraç modeli yaptığımız için en sol üzteki kare 0,0 konumunu temsil eder 1 yanındaki 1,0 ı temsil eder 0,0 altındaki ise 0,1 i temsil eder bu yüzden toplamları x+y nin 2 ye bölünüyorsa (yani çiftse) renk1 bölünmüyorsa (yani tek ise) renk 2 glicek oraya ve böyle böyle satranç tahtası çizilicek. normalde buradaki kodun orjinali "(x + y) % 2" buydu lakin ben kod çalışıyormu diye bir siteden bakarken kodda pikseller çok küçük olduğu için desen çözünürlüğü çok kötü gözüküyordu bende böyle değiştirdim güzel gözüksün diye.
               dosya.write(str(renk1[0]) + " " + str(renk1[1]) + " " + str(renk1[2]) + "\n")
            else:
               dosya.write(str(renk2[0]) + " " + str(renk2[1]) + " " + str(renk2[2]) + "\n")
      
    case 2:
      for y in range(yukseklik):
         for x in range(genislik):
            if y < yukseklik / 3:
                dosya.write(str(renk1[0]) + " " + str(renk1[1]) + " " + str(renk1[2]) + "\n")
            elif y < 2*yukseklik / 3:
                dosya.write(str(renk2[0]) + " " + str(renk2[1]) + " " + str(renk2[2]) + "\n")
            else:
                dosya.write(str(renk3[0]) + " " + str(renk3[1]) + " " + str(renk3[2]) + "\n")
      
    
    
    case 3:
        for y in range(yukseklik):    
           for x in range(genislik):       
                if genislik == 1:      
                    t = 0
                else:    
                      t = x / (genislik - 1)                                                                   #burada amaç girilen renklerin renk geçişini ayarlamak 
               
               
                r = int(renk1[0] + (renk2[0] - renk1[0]) * t)                                            #burada amaç girilen rengin kırmızı değerini azaltmak yani renkleri birbirine yaklaştırmak için kullanılan bir şey gibi görebiliriz   
                g = int(renk1[1] + (renk2[1] - renk1[1]) * t)
                b = int(renk1[2] + (renk2[2] - renk1[2]) * t)
                dosya.write(str(r) + " " + str(g) + " " + str(b) + "\n")
       
dosya.close()       
       
        






































