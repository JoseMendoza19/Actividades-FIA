print("=" * 55)
print("       SISTEMA DE AUTODIAGNÓSTICO DE EQUIPO")
print("=" * 55)

while True:
    print("\n" + "-" * 55)
    print("INICIANDO DIAGNÓSTICO...")
    print("-" * 55)
    
    electricidad = input("¿Tiene electricidad? (si/no): ").lower()
    
    if electricidad != "si":
        print("\n PROBLEMA DETECTADO:")
        print("Revisa tu luz / suministro eléctrico.")
        print("El diagnóstico se reiniciará después de revisar la electricidad.")
        continue
    
    enciende = input("¿Tu equipo enciende? (si/no): ").lower()
    
    if enciende != "si":
        print("\n PROBLEMA DETECTADO:")
        print("Revisa las conexiones o el botón de encendido.")
        print("El diagnóstico se reiniciará después de revisar las conexiones.")
        continue
    
    imagen = input("¿Da imagen? (si/no): ").lower()
    
    if imagen == "si":
        print("\n" + "=" * 55)
        print(" TODO CORRECTO")
        print("=" * 55)
        print("Tu equipo funciona correctamente.")
        print("Diagnóstico completado exitosamente.")
        break
    else:
        print("\n PROBLEMA DETECTADO:")
        print("El equipo enciende pero no da imagen.")
        print("Revisa: cable de video, configuración de pantalla, o componentes internos.")
        print("El diagnóstico se reiniciará después de revisar el problema de imagen.")
        continue