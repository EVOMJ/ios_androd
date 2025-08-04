import os

os.mkdir("Projetos")
print("Pasta criada!")


open("projetos/matematica.txt","w").close()
open("projetos/ciencias.txt","w").close()
open("projetos/portugues.txt","w").close()


os.rename("Projetos/matematica.txt", "Projetos/historia.txt")


if os.path.exists("projetos/ciencias.txt"):
    os.remove("projetos/ciencias.txt")
    print("Arquivo apagado")
else:
    print("Arquivo não encontrado")



