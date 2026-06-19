ja_oder_nein = 0
name = input("Was ist dein name:")
print(f"hello {name} welcome to cat advedcur")
eingabe_eins = input(f"mödchten sie die mision Katzen jungle und hölen endeckung {name} ja oder nein schreibe ja oder nein klein!")
if eingabe_eins == "ja" or eingabe_eins == "nein" : 
   if eingabe_eins == "ja":
     ja_oder_nein = 2
   else:
      ja_oder_nein = 0
      print(f"du kanst das program schleißen und öfnen wenn du bereit bist {name}")
else:
   if eingabe_eins == "Ja" or eingabe_eins == "JA" or eingabe_eins == "jA" or eingabe_eins == "NEIN" or eingabe_eins == "Nein" or eingabe_eins == "nEin" or eingabe_eins == "neIn" or eingabe_eins == "neiN" or eingabe_eins == "NEin" or eingabe_eins == "nEIn" or eingabe_eins == "neIN" or eingabe_eins == "NeiN" or eingabe_eins == "NeIn" or eingabe_eins == "nEiN":
    print(f"bitte schreibe klein ")
    eingabezwei = input(f"möchtes du jetz die mison starten {name}")
    if eingabe_eins == "ja":
      ja_oder_nein = 2
    else:
      print(f"du kanst das program schleißen und öfnen wenn du bereit bist {name}")
      ja_oder_nein = 0          
   else:  
     print(f"bitte schreibe ja oder nein {name}")   
     eingabezwei = -input(f"möchtes du jetz die mison starten {name}")
     if eingabe_eins == "ja":
      ja_oder_nein = 2
     else:
      print(f"du kanst das program schleißen und öfnen wenn du bereit bist {name}")
      ja_oder_nein = 0
if ja_oder_nein == 2:
  print(f"lass uns mit der mision Katzen jungle und hölen endeckung beginnen {name}")
  print("Du bist gespawnt")
  print("die katze heist luna")
  x = 0
  y = 0 
  ausdauer = 100
  shrit = 0
  print(f"deine position ist X{x} Y{y}")
  print(f"ausdauer {ausdauer}")
  print(f"shritte {shrit}")
  ersteentscheidung = input("Katze steht vor einen Baum soll sie rüber glettern dan tippe ein a soll sie in eine andere richdung gehen tippe b:")
  if ersteentscheidung == "a":
   print(f"ende dein weg über dem baum geganen dein ende die katze hat ein see gefunden und enspant sich dadrinne sie blieb dort bis  ihr lebens ende.")
   x = 1
   y = 0
   shrit = 1
   ausdauer = ausdauer - shrit * 10
   print(f"kordienaten X{x} Y{y}")
   print(f"ausdauer {ausdauer}")
   print(f"shritte {shrit}")
   print(f"danke fürs spielen {name}")
  else:
   print(f"weg die katze ist in eine andere richtung beim baum gelaufende die Katze hat eine stat gefunden sie wurd eeingefangen und ist jetz glücklich in einer famiele unter gebracht")
   x = 0
   y = 1
   shrit = 1
   ausdauer = ausdauer - shrit * 10
   print(f"kordienaten X{x} Y{y}")
   print(f"ausdauer {ausdauer}")
   print(f"shritte {shrit}")
   print(f"danke fürs spielen {name}")
   print(f"thüsch {name}")