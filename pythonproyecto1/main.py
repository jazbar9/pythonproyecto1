import os
from time import sleep
"""
PROYECTO 1 : CRUD DE EMPRESAS
NOMBRE : CÉSAR MAYTA
"""

dic_empresas = {
    '100':{
        'razon_social':'TECSUP',
        'direccion' : 'CALLE PERU 123'
    }
}

ANCHO = 50

while(True):
    os.system("clear")
    print(" " * 10 + "GESTIÓN DE EMPRESAS")
    print("="*ANCHO)
    print("""
         [1] REGISTRAR EMPRESA
         [2] MOSTRAR EMPRESAS
         [3] ACTUALIZAR EMPRESA
         [4] ELIMINAR EMPRESA
         [5] SALIR
          """)
    print("=" * ANCHO)
    opcion = int(input('INGRESE OPCIÓN : '))
    os.system("clear")
    if opcion == 1:
        print("=" * ANCHO)
        print(" " * 10 + "REGISTRAR EMPRESA")
        print("=" * ANCHO)
        
        ruc = input("Ingrese RUC: ")
        razon_social = input("Ingrese Razon Social: ")
        direccion = input("Ingrese Direccion: ")
        dic_nueva_empresa = {
            'razon_social': razon_social,
            'direccion': direccion,
        }
        dic_empresas[ruc] = dic_nueva_empresa 
        
    elif opcion == 2:
        print("=" * ANCHO)
        print(" " * 10 + "MOSTRAR EMPRESA")
        print("=" * ANCHO)
        for ruc,info in dic_empresas.items():
            print(f"RUC: {ruc}")
            print(f"Razon Social: {info['razon_social']}")
            print(f"Direccion: {info['direccion']}")
            print('*' * ANCHO)
    elif opcion == 3:
        print("=" * ANCHO)
        print(" " * 10 + "ACTUALIZAR  EMPRESA")
        print("=" * ANCHO)
        ruc = input("Ingrese RUC de la empresa a actualizar : ")
        if ruc in dic_empresas:
            print(f"Empresa Encontrada : {dic_empresas[ruc]['razon_social']}")
            nueva_razon_social = input(f"NUEVO RAZON SOCIAL({dic_empresas[ruc]['razon_social']}) : ")
            nueva_direccion = input(f"NUEVA DIRECCION({dic_empresas[ruc]['direccion']}) : ")
            if nueva_razon_social:
                dic_empresas[ruc]['razon_social'] = nueva_razon_social
            if nueva_direccion:
                dic_empresas[ruc]['email'] = nueva_direccion
            print("ALUMNO ACTUALIZADO EXITOSAMENTE!!!")
        else:
            print('No se econtro el alumno para el DNI ingresado')
    elif opcion == 4:
        print("=" * ANCHO)
        print(" " * 10 + "ELIMINAR EMPRESA")
        print("=" * ANCHO)
        ruc = input("Ingrese RUC de la empresa a eliminar : ")
        if ruc in dic_empresas:
            del dic_empresas[ruc]
            print('ALUMNO ELIMINADO EXITOSAMENTE')
        else:
            print('No se econtro la empresa del RUC ingresado')
    elif opcion == 5:
        print("=" * ANCHO)
        print(" " * 10 + "SALIENDO DEL PROGRAMA")
        print("=" * ANCHO)
        sleep(2)
        break
    else:
        print("OPCION NO VALIDA...")
    
    input("Presione ENTER para continuar...")