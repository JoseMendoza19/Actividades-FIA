import queue
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import messagebox, ttk


def iniciar_interfaz(archivo_principal):
    raiz = tk.Tk()
    raiz.title("Logística Mexicana | Análisis inteligente")
    raiz.geometry("1080x720")
    raiz.minsize(850, 600)

    colores = {
        "fondo": "#F1F6F7",
        "azul": "#123B5D",
        "azul_oscuro": "#0B263D",
        "verde": "#19A886",
        "texto": "#183247",
        "secundario": "#5D7485",
        "blanco": "#FFFFFF",
        "borde": "#D9E5E8",
    }
    raiz.configure(bg=colores["fondo"])
    raiz.option_add("*Font", "{Segoe UI} 10")

    estilo = ttk.Style(raiz)
    estilo.theme_use("clam")
    estilo.configure(
        "Analisis.Horizontal.TProgressbar",
        troughcolor="#D9E5E8",
        background=colores["verde"],
        bordercolor="#D9E5E8",
        lightcolor=colores["verde"],
        darkcolor=colores["verde"],
    )

    eventos = queue.Queue()
    proceso_actual = None

    contenedor = tk.Frame(raiz, bg=colores["fondo"], padx=26, pady=22)
    contenedor.pack(fill="both", expand=True)
    encabezado = tk.Frame(
        contenedor, bg=colores["azul_oscuro"], padx=24, pady=20
    )
    encabezado.pack(fill="x")
    tk.Label(
        encabezado,
        text="LOGÍSTICA MEXICANA  /  CENTRO DE ANÁLISIS",
        bg=colores["azul_oscuro"],
        fg="#71D8B8",
        font=("Segoe UI", 9, "bold"),
    ).pack(anchor="w")
    tk.Label(
        encabezado,
        text="Inteligencia para la distribución",
        bg=colores["azul_oscuro"],
        fg=colores["blanco"],
        font=("Segoe UI", 22, "bold"),
    ).pack(anchor="w", pady=(5, 2))
    tk.Label(
        encabezado,
        text="Generación de datos, predicción de retrasos y segmentación de envíos",
        bg=colores["azul_oscuro"],
        fg="#C4D7E2",
    ).pack(anchor="w")

    indicadores = tk.Frame(contenedor, bg=colores["fondo"])
    indicadores.pack(fill="x", pady=14)
    for titulo, valor in (
        ("ENVÍOS SIMULADOS", "1,000,000"),
        ("MODELOS LOGÍSTICOS", "Random Forest  +  K-Means"),
        ("VISIÓN ARTIFICIAL", "CNN  /  MNIST"),
    ):
        tarjeta = tk.Frame(
            indicadores,
            bg=colores["blanco"],
            highlightbackground=colores["borde"],
            highlightthickness=1,
            padx=15,
            pady=12,
        )
        tarjeta.pack(side="left", fill="x", expand=True, padx=(0, 10))
        tk.Label(
            tarjeta,
            text=titulo,
            bg=colores["blanco"],
            fg=colores["secundario"],
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w")
        tk.Label(
            tarjeta,
            text=valor,
            bg=colores["blanco"],
            fg=colores["azul"],
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", pady=(4, 0))

    contenido = tk.Frame(contenedor, bg=colores["fondo"])
    contenido.pack(fill="both", expand=True)
    panel = tk.Frame(
        contenido,
        bg=colores["blanco"],
        highlightbackground=colores["borde"],
        highlightthickness=1,
        padx=18,
        pady=16,
    )
    panel.pack(side="right", fill="y", padx=(14, 0))
    consola = tk.Frame(
        contenido,
        bg=colores["blanco"],
        highlightbackground=colores["borde"],
        highlightthickness=1,
        padx=14,
        pady=14,
    )
    consola.pack(side="left", fill="both", expand=True)

    tk.Label(
        consola,
        text="REGISTRO DEL PROCESO",
        bg=colores["blanco"],
        fg=colores["texto"],
        font=("Segoe UI", 10, "bold"),
    ).pack(anchor="w", pady=(0, 10))
    marco_texto = tk.Frame(consola, bg=colores["azul_oscuro"])
    marco_texto.pack(fill="both", expand=True)
    barra = ttk.Scrollbar(marco_texto)
    barra.pack(side="right", fill="y")
    registro = tk.Text(
        marco_texto,
        bg=colores["azul_oscuro"],
        fg="#D8E8EF",
        insertbackground=colores["blanco"],
        selectbackground=colores["verde"],
        font=("Consolas", 9),
        wrap="word",
        relief="flat",
        padx=12,
        pady=12,
        yscrollcommand=barra.set,
        state="disabled",
    )
    registro.pack(side="left", fill="both", expand=True)
    barra.configure(command=registro.yview)

    def agregar_linea(texto):
        registro.configure(state="normal")
        registro.insert("end", texto)
        registro.see("end")
        registro.configure(state="disabled")

    agregar_linea(
        "Listo para iniciar el análisis.\n"
        "El proceso completo puede tardar y requiere conexión a internet "
        "para descargar MNIST.\n\n"
    )

    estado = tk.StringVar(value="En espera")
    tk.Label(
        panel,
        text="CONTROL",
        bg=colores["blanco"],
        fg=colores["texto"],
        font=("Segoe UI", 10, "bold"),
    ).pack(anchor="w")
    tk.Label(
        panel,
        text="Ejecuta el flujo completo de análisis y entrenamiento.",
        bg=colores["blanco"],
        fg=colores["secundario"],
        wraplength=205,
        justify="left",
    ).pack(anchor="w", pady=(8, 18))

    barra_progreso = ttk.Progressbar(
        panel,
        mode="indeterminate",
        style="Analisis.Horizontal.TProgressbar",
        length=205,
    )
    barra_progreso.pack(fill="x", pady=(0, 14))
    etiqueta_estado = tk.Label(
        panel,
        textvariable=estado,
        bg=colores["blanco"],
        fg=colores["secundario"],
        anchor="w",
    )
    etiqueta_estado.pack(fill="x", pady=(0, 12))

    boton_iniciar = tk.Button(
        panel,
        text="Iniciar análisis",
        bg=colores["verde"],
        fg=colores["blanco"],
        activebackground="#148F73",
        activeforeground=colores["blanco"],
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        padx=12,
        pady=10,
    )
    boton_iniciar.pack(fill="x")
    boton_detener = tk.Button(
        panel,
        text="Detener proceso",
        bg="#E9F0F2",
        fg=colores["texto"],
        activebackground="#D9E5E8",
        relief="flat",
        cursor="hand2",
        state="disabled",
        padx=12,
        pady=9,
    )
    boton_detener.pack(fill="x", pady=(8, 0))

    tk.Label(
        panel,
        text="Se guardan datos, modelos y gráficas en las carpetas del proyecto.",
        bg=colores["blanco"],
        fg=colores["secundario"],
        wraplength=205,
        justify="left",
    ).pack(anchor="w", pady=(20, 0))

    def leer_salida(proceso):
        if proceso.stdout is not None:
            for linea in iter(proceso.stdout.readline, ""):
                eventos.put(("linea", linea))
            proceso.stdout.close()
        eventos.put(("fin", proceso.wait()))

    detener_solicitado = False

    def iniciar_proceso():
        nonlocal proceso_actual, detener_solicitado
        detener_solicitado = False
        try:
            proceso_actual = subprocess.Popen(
                [sys.executable, "-u", archivo_principal, "--worker"],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
            )
        except OSError as error:
            messagebox.showerror(
                "No se pudo iniciar",
                "No fue posible iniciar el análisis:\n{}".format(error),
                parent=raiz,
            )
            return

        estado.set("Análisis en ejecución")
        boton_iniciar.configure(state="disabled")
        boton_detener.configure(state="normal")
        barra_progreso.start(12)
        agregar_linea("\n" + "=" * 58 + "\nIniciando análisis...\n\n")
        threading.Thread(
            target=leer_salida,
            args=(proceso_actual,),
            daemon=True,
        ).start()

    def detener_proceso():
        nonlocal detener_solicitado
        if proceso_actual is not None and proceso_actual.poll() is None:
            detener_solicitado = True
            proceso_actual.terminate()
            estado.set("Solicitando detención...")
            boton_detener.configure(state="disabled")

    def revisar_eventos():
        nonlocal proceso_actual
        try:
            while True:
                tipo, valor = eventos.get_nowait()
                if tipo == "linea":
                    agregar_linea(valor)
                else:
                    barra_progreso.stop()
                    boton_iniciar.configure(state="normal")
                    boton_detener.configure(state="disabled")
                    if detener_solicitado:
                        estado.set("Proceso detenido")
                        agregar_linea("\nAnálisis detenido por el usuario.\n")
                    elif valor == 0:
                        estado.set("Análisis completado")
                        agregar_linea("\nAnálisis completado correctamente.\n")
                    else:
                        estado.set("Proceso finalizado con errores")
                        agregar_linea(
                            "\nEl proceso terminó con código {}.\n".format(valor)
                        )
                    proceso_actual = None
        except queue.Empty:
            pass
        raiz.after(100, revisar_eventos)

    def cerrar_ventana():
        if proceso_actual is not None and proceso_actual.poll() is None:
            confirmar = messagebox.askyesno(
                "Análisis en ejecución",
                "El proceso sigue activo. ¿Deseas detenerlo y cerrar la ventana?",
                parent=raiz,
            )
            if not confirmar:
                return
            proceso_actual.terminate()
            raiz.after(100, esperar_cierre)
            return
        raiz.destroy()

    def esperar_cierre():
        if proceso_actual is not None and proceso_actual.poll() is None:
            raiz.after(100, esperar_cierre)
        else:
            raiz.destroy()

    boton_iniciar.configure(command=iniciar_proceso)
    boton_detener.configure(command=detener_proceso)
    raiz.protocol("WM_DELETE_WINDOW", cerrar_ventana)
    raiz.after(100, revisar_eventos)
    raiz.mainloop()
