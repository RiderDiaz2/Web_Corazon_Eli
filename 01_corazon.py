import time

class Color:
    """Códigos de color ANSI para la terminal."""
    RED = '\x1b[0;31;50m'
    BOLD_RED = '\x1b[1;31;50m'
    BOLD_BLUE = '\x1b[1;34;50m'
    NORMAL = '\x1b[0m'

def cargar_corazon():
    """Lee el patrón del corazón desde un archivo. (Asegúrate de que 'resources/heart_pattern.txt' exista)."""
    with open('resources/heart_pattern.txt', 'r') as f:
        return f.read()

def romantizar(nombre):
    """Remplaza los caracteres del patrón de corazón con las letras del nombre."""
    corazon = cargar_corazon()
    letras = list(nombre.upper() + "♥")
    i = 0
    corazon_modificado = ""
    
    for char in corazon:
        if char == '@' and letras:
            corazon_modificado += letras[i % len(letras)]
            i += 1
        else:
            corazon_modificado += char
            
    return corazon_modificado


def mostrar_mensaje(nombre):
    """Muestra el mensaje de admiración y ánimo con animación línea por línea."""
    
    nombre_capitalizado = nombre.capitalize()
    
    mensaje = (
        f"\n{Color.BOLD_BLUE}🌸 ¡Un mensaje especial para ti, {nombre_capitalizado}! 🌸{Color.NORMAL}\n\n"
        f"Quiero que sepas algo muy importante: eres una persona {Color.BOLD_RED}VERDADERAMENTE INCREÍBLE{Color.NORMAL} y {Color.BOLD_RED}profundamente admirable.{Color.NORMAL}\n"
        f"Tu fuerza y tu carácter son un testimonio de lo maravillosa que eres.\n\n"
        f"Sé que la vida a veces puede ser complicada, pero quiero darte todo mi ánimo.\n"
        f"{Color.BOLD_RED}¡SIGUE ADELANTE!{Color.NORMAL} Tienes la fortaleza para superarlo y brillar aún más.\n"
        f"Recuerda siempre el {Color.BOLD_RED}valioso ser humano que eres{Color.NORMAL} y no permitas que nada apague esa luz. ¡Eres una inspiración!\n"
    )

    for linea in mensaje.split('\n'):
        print(linea)
        time.sleep(0.5)

def main():
    """Función principal: pide el nombre, muestra el corazón y luego el mensaje."""
    
    nombre = input("Nombre de tu persona especial: ").strip() or "Amor"
    
    corazon = romantizar(nombre)
    print(f"\n{Color.BOLD_RED}♥ Formando corazón con el nombre de {nombre.capitalize()}... ♥{Color.NORMAL}\n")
    time.sleep(1)
    
    for linea in corazon.split('\n'):
        if linea.strip():
            print(f"{Color.RED}{linea}{Color.NORMAL}")
            time.sleep(0.2) 
            
    print(f"\n{Color.BOLD_RED}¡Te quiero mucho, {nombre.capitalize()}! ♥{Color.NORMAL}")
    time.sleep(1)
    
    mostrar_mensaje(nombre)


if __name__ == '__main__':
    main()


