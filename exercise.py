lista_personas = [
    ('11111111', 'Pedro', 'Paez', 24),
    ('22222222', 'Fito', 'Garcia', 23),
    ('33333333', 'Leo', 'Peralta', 26),
    ('44444444', 'Bruno', 'Mac', 25),
    ('55555555', 'Nico', 'Zaoral', 27),
    ('44444444', 'Bruno', 'Mac', 25),
]


def ordenar(lista_personas):
    """ El metodo debe devolver una lista con las edades ordenadas de menor a mayor"""
    # extraemos solo las edades (el 4to elemento, indice 3)
    # y luego usamos la función sorted() para ordenarlas
    edades = [persona[3] for persona in lista_personas]
    return sorted(edades)


def convertir_a_diccionario(lista_personas):
    """ Hacer un diccionario que tenga como claves los “dni” y como valores tuplas con nombre, apellido y edad """
    diccionario = {}
    for persona in lista_personas:
        dni = persona[0] # persona[0] es mi clave o key(dni)
        datos = persona [1:] #persona indice 1 al final son el resto de mis datos (nombre, apellido y edad)
        diccionario[dni] = datos
    return diccionario
      


def devolver_edad(lista_personas, dni):
    """ Para la 'lista_personas' devuelve la edad de la persona que tenga el dni definido.
    Tip: intentar usar el método convertir_a_diccionario"""
    # creamos el diccionario como nos recomienda el tip y lo almacenamos en una variable
    diccionario = convertir_a_diccionario(lista_personas)
    if dni in diccionario:
        return diccionario[dni][2]  # devuelve el indice 2 (que es la edad)
    return None


def eliminar_repetidos(lista_personas):
    """ El metodo debe devolver los elementos unicos """
    # un set, por definición, no permite duplicados
    # luego lo convertimos de nuevo a una lista
    return list(set(lista_personas))


def separar_por_edad(lista_personas):
    """ Devolver dos listas
    * lista 1: mayores de 25 (incluido)
    * lista 2: menores de 25
    """
    # usamos "list comprehensions" nuevamente para filtrar
    # persona[3] es la edad
    mayores = [persona for persona in lista_personas if persona[3] >= 25]
    menores = [persona for persona in lista_personas if persona[3] < 25]

    return mayores, menores


def obtener_promedio(lista):
    """ Implementar obtener el promedio de la lista de números que se recibe.
    Capturar con un try/except la excepción de dividir por cero"""
    try:
        # hacemos uso de la funcion sum() y len().
        return sum(lista) / len(lista)
    except ZeroDivisionError: #para evitar que se rompa el progrm
        return 0 #devuelve un 0 pero tmb se puede usar un None


def main():
    """ Este metodo no debe modificarse y es solo a fines de probar el codigo """
    print('Resultados:\n')
    print(' * Edades ordenadas: %s\n' % ordenar(lista_personas))
    print(' * Elementos como diccionario: %s\n' % convertir_a_diccionario(lista_personas))
    print(' * La edad para dni 55555555 es: %s\n' % devolver_edad(lista_personas, '55555555'))
    print(' * Elementos únicos: %s\n' % eliminar_repetidos(lista_personas))
    print(' * Los mayores de 25 son: %s\n' % separar_por_edad(lista_personas)[0])
    print(' * Los menores de 25 son: %s\n' % separar_por_edad(lista_personas)[1])
    print(' * El promedio de las edades es: %s\n' % obtener_promedio(ordenar(lista_personas)))
    print(' * El promedio de una lista vacía es: %s\n' % obtener_promedio([]))

# para ejecutar el main()
if __name__ == "__main__":
    main()