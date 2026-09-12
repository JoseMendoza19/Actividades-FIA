from datetime import datetime


print("=" * 50)
print("       BIENVENIDO AL SISTEMA MEDICO")
print("=" * 50)
print("Este programa ofrece una orientacion medica general, no sustituye a un medico.\n")

nombre_paciente = input("Nombre del paciente: ").strip()
direccion = input("Direccion del paciente: ").strip()
edad = input("Edad del paciente: ").strip()
telefono = input("Telefono del paciente: ").strip()
numero_reporte = datetime.now().strftime("S%H%M%S")

print("\nNumero de consulta medica:", numero_reporte)

fiebre = input("¿Tiene fiebre? (si/no): ").strip().lower() == "si"
temperatura = input("¿Que temperatura tiene? (escriba no se si no la conoce): ").strip()
tos = input("¿Tiene tos? (si/no): ").strip().lower() == "si"
dolor_garganta = input("¿Tiene dolor de garganta? (si/no): ").strip().lower() == "si"
dolor_cuerpo = input("¿Tiene dolor de cuerpo o cansancio? (si/no): ").strip().lower() == "si"
problemas_respirar = input("¿Tiene dificultad para respirar? (si/no): ").strip().lower() == "si"
dolor_pecho = input("¿Tiene dolor fuerte en el pecho? (si/no): ").strip().lower() == "si"
duracion = input("¿Desde hace cuantos dias tiene molestias?: ").strip()
intensidad = input("¿El malestar es leve, moderado o fuerte?: ").strip().lower()
vomito = input("¿Ha tenido vomito repetido? (si/no): ").strip().lower() == "si"
confusion = input("¿Se siente confundido o se ha desmayado? (si/no): ").strip().lower() == "si"
enfermedades_previas = input("¿Tiene alguna enfermedad previa importante? (si/no): ").strip().lower() == "si"
medicamentos = input("¿Toma algun medicamento actualmente? (si/no): ").strip().lower() == "si"
alergias = input("¿Tiene alergias conocidas? (si/no): ").strip().lower() == "si"

print("\n" + "=" * 50)
print("       ORIENTACION MEDICA", numero_reporte)
print("=" * 50)
print("No. de consulta       :", numero_reporte)
print("Nombre del paciente   :", nombre_paciente)
print("Direccion del paciente:", direccion)
print("Edad                  :", edad)
print("Telefono              :", telefono)
print("-" * 50)
print("Sintomas registrados:")
print("Fiebre                 :", fiebre)
print("Temperatura            :", temperatura)
print("Tos                    :", tos)
print("Dolor de garganta      :", dolor_garganta)
print("Dolor de cuerpo        :", dolor_cuerpo)
print("Dificultad respiratoria:", problemas_respirar)
print("Dolor fuerte en pecho  :", dolor_pecho)
print("Duracion               :", duracion, "dias")
print("Intensidad             :", intensidad)
print("Vomito repetido        :", vomito)
print("Confusion o desmayo    :", confusion)
print("Enfermedades previas   :", enfermedades_previas)
print("Medicamentos actuales  :", medicamentos)
print("Alergias conocidas     :", alergias)

if problemas_respirar or dolor_pecho or confusion:
    print("\nOrientacion: Hay señales de alarma que necesitan atencion inmediata.")
    print("- Llame a emergencias o vaya a urgencias ahora.")
    print("- No conduzca si se siente confundido, muy debil o con dolor fuerte.")
elif vomito and (fiebre or dolor_cuerpo):
    print("\nOrientacion: El malestar y el vomito pueden causar deshidratacion.")
    print("- Busque valoracion medica hoy, especialmente si no puede retener liquidos.")
    print("- Tome pequenos sorbos de agua mientras recibe ayuda.")
elif fiebre and tos and dolor_garganta:
    print("\nOrientacion: Los sintomas son compatibles con un cuadro respiratorio.")
    print("- Podria ser un resfriado, gripe u otra causa; hace falta una revision para confirmarlo.")
    print("- Descanse, tome liquidos y consulte si empeora o dura varios dias.")
elif fiebre and dolor_cuerpo:
    print("\nOrientacion: Hay fiebre junto con malestar general.")
    print("- Conviene una consulta medica si la fiebre continua o es alta.")
    print("- No tome medicamentos nuevos sin indicacion, especialmente si tiene alergias o usa otros medicamentos.")
elif tos and dolor_garganta:
    print("\nOrientacion: Hay sintomas de irritacion o infeccion en garganta y vias respiratorias.")
    print("- Tome liquidos y evite humo y polvo.")
    print("- Consulte si aparece fiebre, dificultad para respirar o empeora la tos.")
elif fiebre or tos or dolor_garganta or dolor_cuerpo:
    print("\nOrientacion: Hay sintomas, pero no forman un patron claro con estas respuestas.")
    print("- Vigile su evolucion y considere una consulta si no mejora.")
    print("- La edad, la duracion y sus antecedentes pueden cambiar la importancia de los sintomas.")
else:
    print("\nOrientacion: No se identifican sintomas importantes en este cuestionario.")
    print("- Continue observando su estado y solicite ayuda si aparece algun sintoma nuevo.")

print("\nEste resultado es una orientacion automatizada y no confirma un diagnostico medico.")
print("Un profesional de la salud debe revisar al paciente para dar un diagnostico real.")