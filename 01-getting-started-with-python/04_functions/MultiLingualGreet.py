#This app prints HELLO in user-chosen language
def international_hello (lang):
    if(lang=='English'):
        print("Hello or Hi");
    if(lang=='Spanish'):
        print("¡Hola");
    if(lang == 'French'):
        print("Bonjour");
    if(lang == 'Italian'):
        print("Ciao or Buongiorno");
    if(lang == 'German'):
        print("Guten Tag");
    if(lang == 'Mandarin'):
        print("Nǐ hǎo");
    if(lang == 'Turkish'):
        print("Merhaba");
    if(lang == 'Polish'):
        print("Cześć or Dzień dobry");
    if (lang == 'Hebrew'):
        print("Shalom");
    if (lang == 'Farsi'):
        print("Doorood");
    if (lang == 'Bengali'):
        print("nomoshkar");
        
lang = input("Type your language:");
international_hello(lang);