#the fun thing
plain_text="The ADJECTIVE panda walked to the NOUN and then VERB"
print(plain_text)
plain_text=plain_text.split(" ")
adj=input("Enter ADJECTIVE ")
noun=input("Enter NOUN ")
verb=input("Enter VERB ")
for i in range (len(plain_text)):
    if plain_text[i] =="ADJECTIVE":
        plain_text[i]=adj
for i in range (len(plain_text)):
    if plain_text[i] =="VERB":
        plain_text[i]=verb
for i in range (len(plain_text)):
    if plain_text[i] =="NOUN":
        plain_text[i]=noun
final_text=""
for i in plain_text:
    final_text+=i+" "
print(final_text)
