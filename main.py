from art import logo
print(logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def ceasar(textF, shiftF, directionF):
    textX = ""
        
    for letter in text:
        if letter in alphabet:
            n = alphabet.index(letter)
            x = 1
            while x == 1:
                if directionF == "encode":
                    n += shift
                    if n >= len(alphabet):
                        n = n - len(alphabet) 
                    x=0
                elif directionF == "decode":
                    n -= shift
                    x=0
                else:
                    directionF = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
                    
            textX += alphabet[n]
        else:
            textX += letter
    print(f"The {directionF}d text is {textX}.")
   
 
should_continue = True
while should_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    shift = shift % 26

    ceasar(textF = text, shiftF = shift, directionF = direction)
    
    result= input("Type 'yes' if you want to go again. Otherwise type 'no'").lower()

    if result == "no":
        should_continue = False
        print("Goodbye")
