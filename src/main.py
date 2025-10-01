def main():
    def sumar(a, b):
        return a + b
    
    def restar(a, b):
        return a - b
    
    def multiplicar(a, b):
        return a * b
        
    def dividir(a, b):
        try:
            res=a / b
        except ZeroDivisionError:
            return "Error: División por cero"
        else:
            return res
        
    def calculadora(a, b, operacion):
        if operacion == "sumar":
            return sumar(a, b)
        elif operacion == "restar":
            return restar(a, b)
        elif operacion == "multiplicar":
            return multiplicar(a, b)
        elif operacion == "dividir":
            return dividir(a, b)
        else:
            return "Operación no válida"
        
    resultado=calculadora(13, 0, "dividir")
    print(resultado)

if __name__ == "__main__":
    main()