def cantidad_de_referencias_marca_ford(listado:list)->str:
    """
    Muestra la cantidad de vehiculos referentes a la marca ford.

    Args:
        listado (list): lista de vehiculos con las marcas.
    
    Returns:
        str: mensaje con la cantidad de referencias.
    """
    marca = 'Ford'
    cantidad_marcas = 0
    for i in range(len(listado)):
        if listado[i][1] == marca:
            cantidad_marcas += 1
    
    return f'La cantida de vehiculos con la marca {marca}: |{cantidad_marcas}|'