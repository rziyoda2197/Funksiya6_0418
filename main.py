#1
def sanash():
    for i in range(10, 0, -1):
        print(i)

#2
  def salom_ber(ism, til):
    if til == "uz":
        print(f"Salom, {ism}!")
    elif til == "en":
        print(f"Hello, {ism}!")
    elif til == "ru":
        print(f"Привет, {ism}!")
    else:
        print("Noma'lum til")


#3
def kvadratlar(royxat):
    for x in royxat:
        print(x ** 2)

#4
def formatla(matn, tur):
    if tur == "katta":
        print(matn.upper())
    elif tur == "kichik":
        print(matn.lower())
    elif tur == "teskari":
        print(matn[::-1])
    else:
        print("Noto‘g‘ri format")

  #5
  def juft_interval(boshlanish, tugash):
    for i in range(boshlanish, tugash + 1):
        if i % 2 == 0:
            print(i)
      
