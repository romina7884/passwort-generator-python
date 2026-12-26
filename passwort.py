import random, string
def gen(): l=int(input("Laenge: ")); print("".join(random.choice(string.ascii_letters+string.digits) for _ in range(l))) 
def chk(): p=input("Passwort: "); print("Stark" if len(p) and any(c.isdigit() for c in p) else "Schwach") 
w=input("1:Neu 2:Check: "); gen() if w=="1" else chk() 
