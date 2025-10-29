def mostrar_lista_completa(listado:list)->None:
    """
    Muestra el listado completo.

    Args:
        listado(list): listado de vehiculos a mostrar.
    
    Returns:
        none:
    """
    for i in range(len(listado)):
        print(f'* Vehiculo numero |{i+1}|: {listado[i]}')