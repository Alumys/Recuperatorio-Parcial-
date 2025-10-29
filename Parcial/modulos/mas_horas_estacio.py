def buscar_vehiculo_con_mas_horas_estacionado(listado:list)->str:
    """
    Muestra los datos del vehiculo con mas horas estacionado.

    Args:
        listado (list): listado de vehiculos con las horas.
    
    Returns:
        str: Muestra el vehiculo con mas horas estacionado.
    """
    vehiculo_mayor = listado[0] 
    for i in range(len(listado)):
        if listado[i][-1] > vehiculo_mayor[-1]:
            vehiculo_mayor = listado[i]
    
    return f'El vehiculo con mas horas estacionado: {vehiculo_mayor}'