def cargar_vehiculos(listado_de_vehiculos:list)->list:
    """
    Carga la cantidad de vehiculos deseado.

    Args:
        listado_de_vehiculos (list): Lista a actualizar.
    
    Returns:
        list: Lista de Vehiculos actualizada.
    """
    cantidad_de_vehiculos = int(input('Cuantos vehiculos desea ingresar?'))
    for _ in range(cantidad_de_vehiculos):
        vehiculo_agregado = []
        patente = input('Introduzca la patente: ')
        marca = input('Introduzca la marca: ')
        modelo =  input('Introduzca la modelo: ')
        anio = int(input('Introduzca la anio: '))
        cantidad_de_horas_estacionado = int(input('Introduzca la cantidad de horas estacionado: '))

        vehiculo_agregado += [[patente, marca, modelo, anio, cantidad_de_vehiculos, cantidad_de_horas_estacionado]]
        listado_de_vehiculos += vehiculo_agregado
    
    return listado_de_vehiculos
        
