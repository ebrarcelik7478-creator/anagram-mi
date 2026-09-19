kelime1 = input("Bir kelime giriniz: ")
kelime2 = input("Bir kelime daha giriniz: ")

def anagram(kelime1, kelime2):
    if len(kelime1) != len(kelime2):
        return False

    for harf in kelime1:
        if harf not in kelime2:
            return False

    return True

if anagram(kelime1,kelime2):
    print("Bu kelimeler anagram.")
else:
    print("Anagram değil.")