meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "SHEESH" : "onaylamamak",
            "CREEPY" : "korkunç"
            }
meme_dict["ROFL"] = "bir şakaya karşılık cevap"
meme_dict["AGGRO"] = "agresifleşmek/sinirlenmek"

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ").upper()


if word in meme_dict.keys():
    print(meme_dict[word])
else:
   print("Kelime bulunamadı")
