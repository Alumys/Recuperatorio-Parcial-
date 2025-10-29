def mostrar_vehiculos_con_mas_de_cuatro_horas_estacionados(listado:list)->None | str:
    """
    Muestra todos los vehiculos que tienen mas de cuatro horas estacionados

    Args:
        listado (list): lista de vehiculos con sus horas.
    
    Returns:
        none:

        str: si no se encuentran vehiculos con la condicion.
    """
    horas = 4
    cantidad_de_vehiculos = 0
    for i in range(len(listado)):
        if listado[i][-1] > horas:
            cantidad_de_vehiculos += 1
    
    return f'La cantidad de vehiculos que superan las cuatro horas es de: |{cantidad_de_vehiculos}|'

