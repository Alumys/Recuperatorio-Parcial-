import modulos.cargador_vehiculos as opcion_uno
import modulos.mostrador_listado as opcion_dos
import modulos.buscador_patente as opcion_tres
# import modulos.ordenar_por_anio_descendentemente as opcion_cuatro 
import modulos.mas_horas_estacio as opcion_cinco
import modulos.menos_horas_estacio as opcion_seis
import modulos.vhiclos_con_ctro_horas as opcion_siete
import modulos.cantidad_ref_ford as opcion_nueve

def interactuar_menu_de_gestion():
    """
    Menu interactuable del programa de Vehiculos.

    Args:
        none

    Returns:
        none
    """
    vehiculos = []
    seleccion_usuario = 10
    verificador_usuario_agregar = 0
    while seleccion_usuario != 0:
        print('#----------------------------------------------------------#')
        print('~ Seleccione la opcion que desea ~')
        print('1- Cargar Vehículos')
        print('2- Mostrar Lista Completa')
        print('3- Buscar Vehículo por Patente ')
        print('4- Ordenar Vehículos por Año (Descendente)')
        print('5- Vehículo con Más Horas Estacionado ')
        print('6- Vehículo con Menos Horas Estacionado')
        print('7- Cantidad de Vehículos con Más de 4 Horas Estacionados')
        print('8- Promedio de Horas Estacionadas')
        print('9- Cantidad de Vehículos con Marca “Ford”')
        print('0- Salir del Sistema.')
        print('#----------------------------------------------------------#')
        seleccion_usuario = int(input('Escoja la opcion: '))
        
        if verificador_usuario_agregar == 0 and seleccion_usuario > 1:
            print('No agregaste ningun vehiculo como para accionar con eso...')
            print('Agrega vehiculos antes!')
            continue

        match seleccion_usuario:
            case 1:
                vehiculos = opcion_uno.cargar_vehiculos(vehiculos)
            case 2: 
                opcion_dos.mostrar_lista_completa(vehiculos)
            case 3:
                print(opcion_tres.buscar_vehículo_por_patente(vehiculos))
            case 4: # Bubble? - no terminado#
                pass
            case 5: 
                print(opcion_cinco.buscar_vehiculo_con_mas_horas_estacionado(vehiculos))
            case 6: 
                print(opcion_seis.buscar_vehiculo_con_menos_horas_estacionado(vehiculos))
            case 7: 
                print(opcion_siete.mostrar_vehiculos_con_mas_de_cuatro_horas_estacionados(vehiculos))
            case 8:
                pass
            case 9: # Cantidad de Vehículos con Marca “Ford” (no lo probe...)#
                print(opcion_nueve.cantidad_de_referencias_marca_ford(vehiculos))
            case 0:
                print('Saliendo del menu....')
            case _:
                pass

