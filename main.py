meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "RIZZ":"Karizma, birini kolayca etkileme becerisi.",
            "GHOSTLAMAK": "Açıklama yapmadan aniden iletişimi kesmek",
            "NPC": "Kendi iradesi olmadan, robot gibi kalıplaşmış tepkiler veren kişi.",
            "BRAINROT": "Aşırı sosyal medya tüketiminden kaynaklanan absürt internet mizahı."
            }
word = input(" Enter the word you do not understand. (Please write all upper!): ").upper()
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Maalesef sölükte yok efendim.")
print("Anladınız mı efendim?")

