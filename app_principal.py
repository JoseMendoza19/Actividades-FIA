import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime


class AppPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistemas Integrados")
        self.geometry("800x600")
        self.configure(bg="#f0f0f0")
        
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Agregar todas las pestañas
        self.agregar_sistema_medico()
        self.agregar_diagnostico_dispositivos()
        self.agregar_autodiagnostico_simple()
        self.agregar_tabla_verdad()
        self.agregar_evaluacion_simple()
        self.agregar_autorizacion_examen()
    
    def agregar_sistema_medico(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Sistema Médico")
        
        # Campos de entrada
        ttk.Label(frame, text="=== SISTEMA MÉDICO ===", font=("Arial", 14, "bold")).pack(pady=10)
        
        datos_frame = ttk.LabelFrame(frame, text="Datos del Paciente")
        datos_frame.pack(fill="x", padx=10, pady=5)
        
        entries = {}
        campos = ["Nombre", "Dirección", "Edad", "Teléfono"]
        for campo in campos:
            f = ttk.Frame(datos_frame)
            f.pack(fill="x", padx=5, pady=2)
            ttk.Label(f, text=f"{campo}:", width=15).pack(side="left")
            entry = ttk.Entry(f)
            entry.pack(side="left", fill="x", expand=True)
            entries[campo.lower()] = entry
        
        # Síntomas
        sintomas_frame = ttk.LabelFrame(frame, text="Síntomas")
        sintomas_frame.pack(fill="x", padx=10, pady=5)
        
        checkboxes = {}
        sintomas = [
            "Fiebre", "Tos", "Dolor de garganta", "Dolor de cuerpo",
            "Dificultad para respirar", "Dolor fuerte en pecho", "Vómito repetido",
            "Confusión o desmayo", "Enfermedades previas", "Medicamentos actuales", "Alergias"
        ]
        
        for i, sintoma in enumerate(sintomas):
            var = tk.BooleanVar()
            cb = ttk.Checkbutton(sintomas_frame, text=sintoma, variable=var)
            cb.grid(row=i//2, column=i%2, sticky="w", padx=10, pady=2)
            checkboxes[sintoma.lower()] = var
        
        # Campos adicionales
        extra_frame = ttk.LabelFrame(frame, text="Información Adicional")
        extra_frame.pack(fill="x", padx=10, pady=5)
        
        f1 = ttk.Frame(extra_frame)
        f1.pack(fill="x", padx=5, pady=2)
        ttk.Label(f1, text="Temperatura:", width=15).pack(side="left")
        temp_entry = ttk.Entry(f1)
        temp_entry.pack(side="left", fill="x", expand=True)
        
        f2 = ttk.Frame(extra_frame)
        f2.pack(fill="x", padx=5, pady=2)
        ttk.Label(f2, text="Duración (días):", width=15).pack(side="left")
        duracion_entry = ttk.Entry(f2)
        duracion_entry.pack(side="left", fill="x", expand=True)
        
        f3 = ttk.Frame(extra_frame)
        f3.pack(fill="x", padx=5, pady=2)
        ttk.Label(f3, text="Intensidad:", width=15).pack(side="left")
        intensidad_combo = ttk.Combobox(f3, values=["leve", "moderado", "fuerte"])
        intensidad_combo.pack(side="left", fill="x", expand=True)
        
        # Botón y resultado
        ttk.Button(frame, text="Generar Diagnóstico", 
                  command=lambda: self.generar_diagnostico_medico(entries, checkboxes, temp_entry, duracion_entry, intensidad_combo, resultado_text)).pack(pady=10)
        
        resultado_text = scrolledtext.ScrolledText(frame, height=15, width=70)
        resultado_text.pack(padx=10, pady=5)
    
    def generar_diagnostico_medico(self, entries, checkboxes, temp_entry, duracion_entry, intensidad_combo, resultado_text):
        nombre = entries["nombre"].get()
        direccion = entries["dirección"].get()
        edad = entries["edad"].get()
        telefono = entries["telefono"].get()
        temperatura = temp_entry.get()
        duracion = duracion_entry.get()
        intensidad = intensidad_combo.get()
        
        numero_reporte = datetime.now().strftime("S%H%M%S")
        
        fiebre = checkboxes["fiebre"].get()
        tos = checkboxes["tos"].get()
        dolor_garganta = checkboxes["dolor de garganta"].get()
        dolor_cuerpo = checkboxes["dolor de cuerpo"].get()
        problemas_respirar = checkboxes["dificultad para respirar"].get()
        dolor_pecho = checkboxes["dolor fuerte en pecho"].get()
        vomito = checkboxes["vómito repetido"].get()
        confusion = checkboxes["confusión o desmayo"].get()
        
        resultado = f"""
{'=' * 50}
       ORIENTACIÓN MÉDICA {numero_reporte}
{'=' * 50}
No. de consulta       : {numero_reporte}
Nombre del paciente   : {nombre}
Dirección del paciente: {direccion}
Edad                  : {edad}
Teléfono              : {telefono}
{'-' * 50}
Síntomas registrados:
Fiebre                 : {fiebre}
Temperatura            : {temperatura}
Tos                    : {tos}
Dolor de garganta      : {dolor_garganta}
Dolor de cuerpo        : {dolor_cuerpo}
Dificultad respiratoria: {problemas_respirar}
Dolor fuerte en pecho  : {dolor_pecho}
Duración               : {duracion} días
Intensidad             : {intensidad}
Vómito repetido        : {vomito}
Confusión o desmayo    : {confusion}
"""
        
        if problemas_respirar or dolor_pecho or confusion:
            resultado += "\nOrientación: Hay señales de alarma que necesitan atención inmediata.\n"
            resultado += "- Llame a emergencias o vaya a urgencias ahora.\n"
            resultado += "- No conduzca si se siente confundido, muy débil o con dolor fuerte.\n"
        elif vomito and (fiebre or dolor_cuerpo):
            resultado += "\nOrientación: El malestar y el vómito pueden causar deshidratación.\n"
            resultado += "- Busque valoración médica hoy, especialmente si no puede retener líquidos.\n"
            resultado += "- Tome pequeños sorbos de agua mientras recibe ayuda.\n"
        elif fiebre and tos and dolor_garganta:
            resultado += "\nOrientación: Los síntomas son compatibles con un cuadro respiratorio.\n"
            resultado += "- Podría ser un resfriado, gripe u otra causa; hace falta una revisión para confirmarlo.\n"
            resultado += "- Descanse, tome líquidos y consulte si empeora o dura varios días.\n"
        elif fiebre and dolor_cuerpo:
            resultado += "\nOrientación: Hay fiebre junto con malestar general.\n"
            resultado += "- Conviene una consulta médica si la fiebre continúa o es alta.\n"
            resultado += "- No tome medicamentos nuevos sin indicación.\n"
        elif tos and dolor_garganta:
            resultado += "\nOrientación: Hay síntomas de irritación o infección en garganta y vías respiratorias.\n"
            resultado += "- Tome líquidos y evite humo y polvo.\n"
            resultado += "- Consulte si aparece fiebre, dificultad para respirar o empeora la tos.\n"
        elif fiebre or tos or dolor_garganta or dolor_cuerpo:
            resultado += "\nOrientación: Hay síntomas, pero no forman un patrón claro con estas respuestas.\n"
            resultado += "- Vigile su evolución y considere una consulta si no mejora.\n"
        else:
            resultado += "\nOrientación: No se identifican síntomas importantes en este cuestionario.\n"
            resultado += "- Continue observando su estado y solicite ayuda si aparece algún síntoma nuevo.\n"
        
        resultado += "\nEste resultado es una orientación automatizada y no confirma un diagnóstico médico.\n"
        resultado += "Un profesional de la salud debe revisar al paciente para dar un diagnóstico real."
        
        resultado_text.delete(1.0, tk.END)
        resultado_text.insert(tk.END, resultado)
    
    def agregar_diagnostico_dispositivos(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Diagnóstico Dispositivos")
        
        ttk.Label(frame, text="=== DIAGNÓSTICO DE DISPOSITIVOS ===", font=("Arial", 14, "bold")).pack(pady=10)
        
        # Datos usuario
        datos_frame = ttk.LabelFrame(frame, text="Datos del Usuario")
        datos_frame.pack(fill="x", padx=10, pady=5)
        
        entries = {}
        for campo in ["Nombre", "Dirección"]:
            f = ttk.Frame(datos_frame)
            f.pack(fill="x", padx=5, pady=2)
            ttk.Label(f, text=f"{campo}:", width=15).pack(side="left")
            entry = ttk.Entry(f)
            entry.pack(side="left", fill="x", expand=True)
            entries[campo.lower()] = entry
        
        # Selección de dispositivo
        dispositivo_frame = ttk.LabelFrame(frame, text="Tipo de Dispositivo")
        dispositivo_frame.pack(fill="x", padx=10, pady=5)
        
        self.tipo_dispositivo = tk.StringVar(value="PC")
        dispositivos = ["PC", "Laptop", "Servidor", "Tablet"]
        for disp in dispositivos:
            ttk.Radiobutton(dispositivo_frame, text=disp, variable=self.tipo_dispositivo, value=disp).pack(side="left", padx=10)
        
        # Electricidad
        self.electricidad = tk.BooleanVar(value=True)
        ttk.Checkbutton(frame, text="Tiene electricidad", variable=self.electricidad).pack(pady=5)
        
        ttk.Button(frame, text="Generar Diagnóstico", 
                  command=lambda: self.generar_diagnostico_dispositivo(entries, resultado_text)).pack(pady=10)
        
        resultado_text = scrolledtext.ScrolledText(frame, height=15, width=70)
        resultado_text.pack(padx=10, pady=5)
    
    def generar_diagnostico_dispositivo(self, entries, resultado_text):
        nombre = entries["nombre"].get()
        direccion = entries["dirección"].get()
        tipo = self.tipo_dispositivo.get()
        electricidad = self.electricidad.get()
        
        numero_reporte = datetime.now().strftime("R%H%M%S")
        
        resultado = f"""
{'=' * 50}
       DIAGNÓSTICO DEL REPORTE {numero_reporte}
{'=' * 50}
No. de reporte        : {numero_reporte}
Nombre del usuario    : {nombre}
Dirección             : {direccion}
Tipo de equipo       : {tipo}
{'-' * 50}
Electricidad detectada: {electricidad}
"""
        
        if not electricidad:
            resultado += "\nDiagnóstico: El dispositivo no recibe alimentación eléctrica.\n"
            resultado += "- No es posible realizar otras funciones del dispositivo.\n"
            resultado += "- Revisar el cable de corriente, el enchufe y la instalación eléctrica.\n"
            resultado += "- Revisar el no-break o regulador, si existe.\n"
        else:
            resultado += "\nDiagnóstico: El dispositivo recibe alimentación eléctrica.\n"
            resultado += "- El diagnóstico específico requiere información adicional.\n"
            resultado += "- Para un diagnóstico completo, responda las preguntas específicas del dispositivo.\n"
        
        resultado_text.delete(1.0, tk.END)
        resultado_text.insert(tk.END, resultado)
    
    def agregar_autodiagnostico_simple(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Autodiagnóstico Simple")
        
        ttk.Label(frame, text="=== SISTEMA DE AUTODIAGNÓSTICO ===", font=("Arial", 14, "bold")).pack(pady=10)
        
        self.auto_electricidad = tk.StringVar(value="si")
        self.auto_enciende = tk.StringVar(value="si")
        self.auto_imagen = tk.StringVar(value="si")
        
        preguntas_frame = ttk.LabelFrame(frame, text="Preguntas de Diagnóstico")
        preguntas_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(preguntas_frame, text="¿Tiene electricidad?").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        ttk.Combobox(preguntas_frame, textvariable=self.auto_electricidad, values=["si", "no"], width=10).grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(preguntas_frame, text="¿Tu equipo enciende?").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        ttk.Combobox(preguntas_frame, textvariable=self.auto_enciende, values=["si", "no"], width=10).grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(preguntas_frame, text="¿Da imagen?").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        ttk.Combobox(preguntas_frame, textvariable=self.auto_imagen, values=["si", "no"], width=10).grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(frame, text="Ejecutar Diagnóstico", 
                  command=lambda: self.ejecutar_autodiagnostico(resultado_text)).pack(pady=10)
        
        resultado_text = scrolledtext.ScrolledText(frame, height=10, width=70)
        resultado_text.pack(padx=10, pady=5)
    
    def ejecutar_autodiagnostico(self, resultado_text):
        electricidad = self.auto_electricidad.get().lower()
        enciende = self.auto_enciende.get().lower()
        imagen = self.auto_imagen.get().lower()
        
        resultado = "-" * 55 + "\n"
        resultado += "INICIANDO DIAGNÓSTICO...\n"
        resultado += "-" * 55 + "\n\n"
        
        if electricidad != "si":
            resultado += "PROBLEMA DETECTADO:\n"
            resultado += "Revisa tu luz / suministro eléctrico.\n"
            resultado += "El diagnóstico se reiniciará después de revisar la electricidad.\n"
        elif enciende != "si":
            resultado += "PROBLEMA DETECTADO:\n"
            resultado += "Revisa las conexiones o el botón de encendido.\n"
            resultado += "El diagnóstico se reiniciará después de revisar las conexiones.\n"
        elif imagen == "si":
            resultado += "=" * 55 + "\n"
            resultado += "TODO CORRECTO\n"
            resultado += "=" * 55 + "\n"
            resultado += "Tu equipo funciona correctamente.\n"
            resultado += "Diagnóstico completado exitosamente.\n"
        else:
            resultado += "PROBLEMA DETECTADO:\n"
            resultado += "El equipo enciende pero no da imagen.\n"
            resultado += "Revisa: cable de video, configuración de pantalla, o componentes internos.\n"
            resultado += "El diagnóstico se reiniciará después de revisar el problema de imagen.\n"
        
        resultado_text.delete(1.0, tk.END)
        resultado_text.insert(tk.END, resultado)
    
    def agregar_tabla_verdad(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Tabla de Verdad")
        
        ttk.Label(frame, text="=== TABLA DE VERDAD ===", font=("Arial", 14, "bold")).pack(pady=10)
        
        ttk.Button(frame, text="Generar Tabla", command=lambda: self.generar_tabla_verdad(resultado_text)).pack(pady=10)
        
        resultado_text = scrolledtext.ScrolledText(frame, height=15, width=70)
        resultado_text.pack(padx=10, pady=5)
    
    def generar_tabla_verdad(self, resultado_text):
        resultado = "P | Q | AND | OR | XOR | COND | BICOND\n"
        resultado += "-" * 35 + "\n"
        
        for p in [1, 0]:
            for q in [1, 0]:
                and_res = 1 if p == 1 and q == 1 else 0
                or_res = 1 if p == 1 or q == 1 else 0
                xor_res = 1 if p != q else 0
                cond_res = 1 if p == 0 or q == 1 else 0
                bicond_res = 1 if p == q else 0
                
                resultado += f"{p} | {q} |  {and_res}  |  {or_res} |  {xor_res}  |  {cond_res}  |   {bicond_res}\n"
        
        resultado_text.delete(1.0, tk.END)
        resultado_text.insert(tk.END, resultado)
    
    def agregar_evaluacion_simple(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Evaluación Simple")
        
        ttk.Label(frame, text="=== SISTEMA DE EVALUACIÓN DEL ALUMNO ===", font=("Arial", 14, "bold")).pack(pady=10)
        
        input_frame = ttk.LabelFrame(frame, text="Datos del Alumno")
        input_frame.pack(fill="x", padx=10, pady=5)
        
        f1 = ttk.Frame(input_frame)
        f1.pack(fill="x", padx=5, pady=2)
        ttk.Label(f1, text="Asistencia (%):", width=15).pack(side="left")
        self.asistencia_entry = ttk.Entry(f1)
        self.asistencia_entry.pack(side="left", fill="x", expand=True)
        
        f2 = ttk.Frame(input_frame)
        f2.pack(fill="x", padx=5, pady=2)
        ttk.Label(f2, text="Promedio:", width=15).pack(side="left")
        self.promedio_entry = ttk.Entry(f2)
        self.promedio_entry.pack(side="left", fill="x", expand=True)
        
        f3 = ttk.Frame(input_frame)
        f3.pack(fill="x", padx=5, pady=2)
        ttk.Label(f3, text="Proyecto entregado:", width=15).pack(side="left")
        self.proyecto_combo = ttk.Combobox(f3, values=["si", "no"])
        self.proyecto_combo.pack(side="left", fill="x", expand=True)
        
        ttk.Button(frame, text="Evaluar", command=lambda: self.evaluar_simple(resultado_text)).pack(pady=10)
        
        resultado_text = scrolledtext.ScrolledText(frame, height=10, width=70)
        resultado_text.pack(padx=10, pady=5)
    
    def evaluar_simple(self, resultado_text):
        try:
            asistencia = float(self.asistencia_entry.get())
            promedio = float(self.promedio_entry.get())
            proyecto = self.proyecto_combo.get().lower()
            
            P = asistencia >= 80
            Q = promedio >= 8
            R = proyecto == "si"
            
            resultado = "--- Evaluación de proposiciones ---\n"
            resultado += f"P - Asistencia suficiente: {P}\n"
            resultado += f"Q - Promedio aprobatorio: {Q}\n"
            resultado += f"R - Proyecto entregado: {R}\n\n"
            
            resultado_final = P and Q and R
            
            resultado += "--- Resultado final ---\n"
            if resultado_final:
                resultado += "El alumno PUEDE presentar el examen final.\n"
            else:
                resultado += "El alumno NO puede presentar el examen final.\n"
            
            resultado_text.delete(1.0, tk.END)
            resultado_text.insert(tk.END, resultado)
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos para asistencia y promedio.")
    
    def agregar_autorizacion_examen(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Autorización Examen")
        
        ttk.Label(frame, text="=== SISTEMA DE AUTORIZACIÓN PARA EXAMEN ===", font=("Arial", 14, "bold")).pack(pady=10)
        
        input_frame = ttk.LabelFrame(frame, text="Datos del Alumno")
        input_frame.pack(fill="x", padx=10, pady=5)
        
        campos = [
            ("Asistencia (%):", "asistencia"),
            ("Promedio:", "promedio"),
            ("Proyecto (si/no):", "proyecto"),
            ("Adeudos (si/no):", "adeudos"),
            ("Autorización especial (si/no):", "autorizacion"),
            ("Lista oficial (si/no):", "lista")
        ]
        
        self.exam_entries = {}
        for i, (label, key) in enumerate(campos):
            f = ttk.Frame(input_frame)
            f.pack(fill="x", padx=5, pady=2)
            ttk.Label(f, text=label, width=25).pack(side="left")
            if key in ["asistencia", "promedio"]:
                entry = ttk.Entry(f)
                entry.pack(side="left", fill="x", expand=True)
                self.exam_entries[key] = entry
            else:
                combo = ttk.Combobox(f, values=["si", "no"])
                combo.pack(side="left", fill="x", expand=True)
                self.exam_entries[key] = combo
        
        ttk.Button(frame, text="Evaluar Autorización", command=lambda: self.evaluar_autorizacion(resultado_text)).pack(pady=10)
        
        resultado_text = scrolledtext.ScrolledText(frame, height=20, width=70)
        resultado_text.pack(padx=10, pady=5)
    
    def evaluar_autorizacion(self, resultado_text):
        try:
            asistencia = float(self.exam_entries["asistencia"].get())
            promedio = float(self.exam_entries["promedio"].get())
            proyecto = self.exam_entries["proyecto"].get().lower()
            adeudos = self.exam_entries["adeudos"].get().lower()
            autorizacion = self.exam_entries["autorizacion"].get().lower()
            lista = self.exam_entries["lista"].get().lower()
            
            P = asistencia >= 80
            Q = promedio >= 8
            R = proyecto == "si"
            S = adeudos == "no"
            T = autorizacion == "si"
            U = lista == "si"
            
            resultado = "=" * 55 + "\n"
            resultado += "             VALORES DE LAS PROPOSICIONES\n"
            resultado += "=" * 55 + "\n"
            resultado += f"P - Asistencia suficiente : {P}\n"
            resultado += f"Q - Promedio aprobatorio : {Q}\n"
            resultado += f"R - Proyecto entregado   : {R}\n"
            resultado += f"S - Sin adeudos          : {S}\n"
            resultado += f"T - Autorización especial: {T}\n"
            resultado += f"U - Aparece en lista     : {U}\n\n"
            
            resultado += "NEGACIÓN\n"
            resultado += f"¬P = {not P}\n\n"
            
            resultado += "CONJUNCIÓN\n"
            resultado += f"P ∧ Q = {P and Q}\n\n"
            
            resultado += "DISYUNCIÓN\n"
            resultado += f"Q ∨ T = {Q or T}\n\n"
            
            resultado += "CONDICIONAL\n"
            resultado += f"P → Q = {(not P) or Q}\n\n"
            
            resultado += "BICONDICIONAL\n"
            resultado += f"P ↔️ Q = {P == Q}\n\n"
            
            resultado += "EXPRESIÓN CON PARÉNTESIS\n"
            resultado_final = ((P and Q and R and S) or T) and U
            resultado += f"((P ∧ Q ∧ R ∧ S) ∨ T) ∧ U = {resultado_final}\n\n"
            
            resultado += "BICONDICIONAL DE AUTORIZACIÓN\n"
            autorizacion_correcta = T == U
            resultado += f"T ↔️ U = {autorizacion_correcta}\n\n"
            
            resultado += "=" * 55 + "\n"
            resultado += "                  RESULTADO FINAL\n"
            resultado += "=" * 55 + "\n"
            
            if resultado_final:
                resultado += "El alumno PUEDE presentar el examen.\n"
            else:
                resultado += "El alumno NO puede presentar el examen.\n"
            
            if autorizacion_correcta:
                resultado += "La autorización COINCIDE con la lista oficial.\n"
            else:
                resultado += "ADVERTENCIA: La autorización NO coincide con la lista oficial.\n"
            
            resultado_text.delete(1.0, tk.END)
            resultado_text.insert(tk.END, resultado)
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos para asistencia y promedio.")


if __name__ == "__main__":
    app = AppPrincipal()
    app.mainloop()
