def buscar_vehiculo_con_menos_horas_estacionado(listado:list)->str:
    """
    Muestra los datos del vehiculo con menos horas estacionado.

    Args:
        listado (list): listado de vehiculos con las horas.
    
    Returns:
        str: Muestra el vehiculo con menos horas estacionado.
    """
    vehiculo_menor = listado[0] 
    for i in range(len(listado)):
        if vehiculo_menor[-1] > listado[i][-1]:
            vehiculo_menor = listado[i]
    
    return f'El vehiculo con menos horas estacionado: {vehiculo_menor}'