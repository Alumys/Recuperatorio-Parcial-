def buscar_vehículo_por_patente(listado:list)->list|str:
    """
    Busca un vehiculo del listado por medio de patente.
    
    Args:
        listado (list): listado con los vehiculos.
    
    Returns:
        list: informacion del vehiculo encontrado.

        str: mensaje de ausencia de vehiculo.
    """
    patente_a_buscar = input('Introduzca la patente a buscar: ')
    for i in range(len(listado)):
        if patente_a_buscar == listado[i][0]:

            return listado[i]
        
    return f'Vehículo no encontrado'