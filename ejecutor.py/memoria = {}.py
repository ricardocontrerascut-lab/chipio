memoria = {}

def ejecutar(instr):

    if instr["tipo"] == "mostrar":
        print(instr["mensaje"])

    elif instr["tipo"] == "guardar":
        memoria[instr["nombre"]] = instr["valor"]
        print("Guardado")

    else:
        print("No entiendo la instrucción")