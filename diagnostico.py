from datetime import datetime


print("=" * 50)
print("       BIENVENIDO AL SISTEMA DE DIAGNOSTICO")
print("=" * 50)
print("Registre sus datos para generar un reporte.\n")

nombre = input("Nombre del usuario: ").strip()
direccion = input("Direccion del usuario: ").strip()

dispositivos = {
    "1": "PC",
    "2": "Laptop",
    "3": "Servidor",
    "4": "Tablet",
}

print("\nSeleccione el dispositivo que desea diagnosticar:")
for numero, dispositivo in dispositivos.items():
    print(f"{numero}. {dispositivo}")

while True:
    opcion_dispositivo = input("Opcion: ").strip()
    if opcion_dispositivo in dispositivos:
        tipo_equipo = dispositivos[opcion_dispositivo]
        break
    print("Opcion no valida. Seleccione 1, 2, 3 o 4.")

numero_reporte = datetime.now().strftime("R%H%M%S")

print("\nReporte asignado:", numero_reporte)
print("Dispositivo registrado:", tipo_equipo)

electricidad = input("¿Tiene electricidad? (si/no): ") == "si"

if not electricidad:
    print("\n" + "=" * 50)
    print("       DIAGNOSTICO DEL REPORTE", numero_reporte)
    print("=" * 50)
    print("No. de reporte        :", numero_reporte)
    print("Nombre del usuario    :", nombre)
    print("Direccion             :", direccion)
    print("Tipo de equipo       :", tipo_equipo)
    print("-" * 50)
    print("Electricidad detectada: No")
    print("\nDiagnostico: El dispositivo no recibe alimentacion electrica.")
    print("- No es posible realizar otras funciones del dispositivo.")
    print("- Revisar el cable de corriente, el enchufe y la instalacion electrica.")
    print("- Revisar el no-break o regulador, si existe.")
    raise SystemExit

print("\n" + "=" * 50)
print("       DIAGNOSTICO DEL REPORTE", numero_reporte)
print("=" * 50)
print("No. de reporte        :", numero_reporte)
print("Nombre del usuario    :", nombre)
print("Direccion             :", direccion)
print("Tipo de equipo       :", tipo_equipo)
print("-" * 50)
print("Electricidad detectada:", electricidad)
def diagnosticar_pc():
    enciende = input("¿La PC enciende? (si/no): ").lower() == "si"
    if not enciende:
        ventiladores = input("¿Los ventiladores giran? (si/no): ").lower() == "si"
        pitidos = input("¿Emite pitidos al intentar encender? (si/no): ").lower() == "si"
        print("\nDiagnostico de PC: La computadora no enciende.")
        if not ventiladores:
            print("- Revisar la fuente de poder y las conexiones internas.")
        if pitidos:
            print("- Revisar la memoria RAM y la tarjeta madre.")
        print("- Probar el boton de encendido y el cable de corriente.")
        return

    video = input("¿La PC muestra imagen en el monitor? (si/no): ").lower() == "si"
    almacenamiento = input("¿El disco de almacenamiento es reconocido? (si/no): ").lower() == "si"
    print("\nDiagnostico de PC: La computadora recibe energia y enciende.")
    if not video:
        print("- Revisar la tarjeta grafica, la memoria RAM y el cable de video.")
    if not almacenamiento:
        print("- Revisar la conexion y el estado del disco de almacenamiento.")
    if video and almacenamiento:
        print("- No se detectaron fallas principales en la PC.")


def diagnosticar_laptop():
    enciende = input("¿La laptop enciende? (si/no): ").lower() == "si"
    if not enciende:
        carga = input("¿El indicador del cargador enciende? (si/no): ").lower() == "si"
        bateria = input("¿La bateria esta instalada correctamente? (si/no): ").lower() == "si"
        print("\nDiagnostico de Laptop: La laptop no enciende.")
        if not carga:
            print("- Revisar el cargador, su conector y el centro de carga.")
        if not bateria:
            print("- Instalar correctamente la bateria o reemplazarla.")
        print("- Intentar encender la laptop conectada directamente al cargador.")
        return

    bateria = input("¿La bateria conserva la carga? (si/no): ").lower() == "si"
    teclado = input("¿El teclado integrado funciona? (si/no): ").lower() == "si"
    print("\nDiagnostico de Laptop: La laptop enciende correctamente.")
    if not bateria:
        print("- Revisar el desgaste de la bateria y realizar una prueba de carga.")
    if not teclado:
        print("- Revisar el teclado, su cable flex y los controladores.")
    if bateria and teclado:
        print("- No se detectaron fallas principales en la laptop.")


def diagnosticar_servidor():
    inicia = input("¿El servidor inicia sus servicios? (si/no): ").lower() == "si"
    red = input("¿El servidor responde en la red? (si/no): ").lower() == "si"
    respaldos = input("¿Los respaldos recientes estan disponibles? (si/no): ").lower() == "si"
    print("\nDiagnostico de Servidor:")
    if not inicia:
        print("- Revisar los servicios, registros del sistema y almacenamiento.")
    if not red:
        print("- Revisar la tarjeta de red, cableado, IP y conectividad.")
    if not respaldos:
        print("- Generar un respaldo y verificar el espacio disponible.")
    if inicia and red and respaldos:
        print("- Servicios, red y respaldos del servidor funcionan correctamente.")


def diagnosticar_tablet():
    enciende = input("¿La tablet enciende? (si/no): ").lower() == "si"
    if not enciende:
        carga = input("¿Aparece el indicador de carga? (si/no): ").lower() == "si"
        boton = input("¿El boton de encendido responde? (si/no): ").lower() == "si"
        print("\nDiagnostico de Tablet: La tablet no enciende.")
        if not carga:
            print("- Revisar el cargador, el cable y el puerto de carga.")
        if not boton:
            print("- Revisar el boton de encendido o el flex correspondiente.")
        print("- Mantener presionado el boton de encendido para reiniciarla.")
        return

    pantalla = input("¿La pantalla tactil responde? (si/no): ").lower() == "si"
    internet = input("¿La tablet se conecta a internet? (si/no): ").lower() == "si"
    print("\nDiagnostico de Tablet: La tablet enciende correctamente.")
    if not pantalla:
        print("- Reiniciar la tablet y revisar la pantalla tactil.")
    if not internet:
        print("- Revisar Wi-Fi, la configuracion de red y el router.")
    if pantalla and internet:
        print("- No se detectaron fallas principales en la tablet.")


if tipo_equipo == "PC":
    diagnosticar_pc()
elif tipo_equipo == "Laptop":
    diagnosticar_laptop()
elif tipo_equipo == "Servidor":
    diagnosticar_servidor()
else:
    diagnosticar_tablet()