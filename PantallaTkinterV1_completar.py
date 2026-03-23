import tkinter as tk
import tkinter.messagebox

from Event import Event  # Aplicación del patrón Observer


class TkView:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Calculadora")
        # Eventos: patrón Observer
        self.btnsuma = Event()
        self.btnresta = Event()
        self.btnmult = Event()
        self.btndiv = Event()
        # TODO: Añadir eventos para resta, multiplicación y división

        self.setup_ui()

    def setup_ui(self):
        # --- INTERFAZ MUY MUY SIMPLE ---
        # TODO: completar todo lo necesario

        ## CODIGO DE LA VERSION 2 PARA VER LOS BOTONES A LA DERECHA I LAS VENTANAS DE ENTRADAS I RESULTADOS A LA IZQUIERDA
        # --- SECCIÓN DE ENTRADAS ---
        # Creamos un contenedor para las etiquetas y los campos de texto
        frame_entradas = tk.Frame(self.ventana)
        frame_entradas.pack(side=tk.LEFT)

        tk.Label(frame_entradas, text="Número 1:").pack()
        self.entrada1 = tk.Entry(frame_entradas)
        self.entrada1.pack()

        tk.Label(frame_entradas,text="Número 2:").pack()
        self.entrada2 = tk.Entry(frame_entradas)
        self.entrada2.pack()

        self.lbl_resultado = tk.Label(frame_entradas, text="0.000")
        self.lbl_resultado.pack()


        # --- SECCIÓN DE BOTONES ---
        frame_botones = tk.Frame(self.ventana)
        frame_botones.pack(side=tk.RIGHT)

        Spec_botones = ["+", "-", "*", "/"]
        self.botones = []
        for op in Spec_botones:
            b = tk.Button(frame_botones, text=op, command=lambda o=op: self.opera(o))
            b.pack()
            self.botones.append(b)

        # self.btn_suma = tk.Button(frame_botones, text="+", command=lambda: self.opera('+'))
        # self.btn_suma.pack()
        #
        # self.btn_resta = tk.Button(frame_botones, text="-", command=lambda: self.opera('-'))
        # self.btn_resta.pack()
        #
        # self.btn_mult = tk.Button(frame_botones, text="*", command=lambda: self.opera('*'))
        # self.btn_mult.pack()
        #
        # self.btn_div = tk.Button(frame_botones, text="/", command=lambda: self.opera('/'))
        # self.btn_div.pack()

        self.btn_salir = tk.Button(frame_botones, text="Salir", command=self.ventana.quit, bg="red", fg="white")
        self.btn_salir.pack()

        ## V1 INICIAL LO COMENTAMOS PORQUE QUEREMOS QUE LOS BOTONES DEJEN DE ESTAR APILADOS I PONERLOS A GUSTO EN LA PANTALLA

        #tk.Label(self.ventana, text="Número 1:").pack()
        #self.entrada1 = tk.Entry(self.ventana)
        # .pack apila una cosa sobre la otra
        #self.entrada1.pack()

        #tk.Label(self.ventana,text="Número 2:").pack()
        #self.entrada2 = tk.Entry(self.ventana)
        #self.entrada2.pack()

        #self.lbl_resultado = tk.Label(self.ventana, text="0.000")
        #self.lbl_resultado.pack()

        # Cambio: Los botones llaman a 'opera' con la operación como parámetro
        # lambda: funciones anónimas
        #self.btn_suma = tk.Button(self.ventana, text="+", command=lambda: self.opera('+'))
        #self.btn_suma.pack()

        #self.btn_resta = tk.Button(self.ventana, text="-", command=lambda: self.opera('-'))
        #self.btn_resta.pack()

        #self.btn_mult = tk.Button(self.ventana, text="*", command=lambda: self.opera('*'))
        #self.btn_mult.pack()

        #self.btn_div = tk.Button(self.ventana, text="/", command=lambda: self.opera('/'))
        #self.btn_div.pack()

        #self.btn_salir = tk.Button(self.ventana, text="Salir", command=self.ventana.quit, bg="red", fg="white")
        #self.btn_salir.pack()

        # LA MANERA CORRECTA DE HACER ES CON UN BUCLE NO DE CREAR UN BOTON POR BOTON
        # for i in range(20):
        #     botones.append(tk.Button(frame_botones, text="+", command=lambda: self.opera("+")))
        #     botones[-1].pack()
        #
        # for boton in botones:
        #     boton.config(text="Modificado")

    def entrada(self):
        """Retorna (float, float) según el contrato"""
        # para obtener el contenido de un campo usamos .get() en lugar de .text()
        return float(self.entrada1.get()), float(self.entrada2.get())

    def salida(self, valor):
        """Muestra el resultado"""
        # cambiamos el label con config
        self.lbl_resultado.config(text=f"{valor:0.3f}")

    def mensaje(self, prompt, txt):
        """Muestra error con messagebox"""
        tk.messagebox.showerror(prompt, txt)

    def opera(self, op):
        """

        Parameters
        ----------
        op: str
            Operación a realizar: '+', '-', '*', '/'

        """
        # TODO: completar
        if not self.verifica():
            return
        if op == '+':
            self.btnsuma.emit()
        if op == '-':
            self.btnresta.emit()
        if op == '*':
            self.btnmult.emit()
        if op == '/':
            self.btndiv.emit()

    def verifica(self):
        """Verifica que los campos de entrada de Tkinter sean válidos."""
        # TODO: completar
        if not self.entrada1.get() or not self.entrada2.get():
            self.mensaje('Error', 'Ambos campos de entrada deben ser llenados.')
            return False
        if not self.entrada1.get().isnumeric() or not self.entrada2.get().isnumeric():
            self.mensaje('Error', 'Ambos campos de entrada deben ser numéricos.')
            return False
        return True

if __name__ == "__main__":
    from presenter import Presenter
    from Calculadora import Calculadora as Model

    # 1. Crear la ventana raíz de Tkinter
    ventana = tk.Tk()

    # 2. Instanciar el Modelo (Lógica pura e independiente de la UI)
    # Asegúrate de que el nombre coincida con tu clase (Model o Calculadora)
    modelo = Model()

    # 3. Instanciar nuestra nueva Vista de Tkinter (TkView)
    vista = TkView(ventana)

    # 4. Instanciar el Presenter
    # (No se debe modificar respecto, es independiente tras aplicar el patrón Observer)
    # El Presenter se conectará a los Event() de TkView automáticamente
    presentador = Presenter(vista, modelo)

    # 5. Iniciar el bucle de eventos de la interfaz
    ventana.mainloop()
