import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import font as tkfont
import math

class CalculadoraNegraNaranja:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Nox Calculate Pro")
        self.ventana.geometry("400x680")
        
        # --- COLORES SOLICITADOS (Fondo Negro Puro) ---
        self.color_bg = "#000000"         # Fondo principal NEGRO
        self.color_display_bg = "#111111" # Fondo pantalla (Casi negro para contraste)
        self.color_text_num = "#FFFFFF"   # Texto números BLANCO
        self.color_op = "#FF9500"         # Operadores NARANJA vibrante
        self.color_bg_botones = "#222222" # Fondo botones (Gris muy oscuro)
        self.color_bg_op = "#333333"      # Fondo botones operadores (Gris un poco más claro)
        
        self.ventana.configure(bg=self.color_bg)
        self.ventana.resizable(False, False)

        # Definición de Fuentes
        self.fuente_pantalla = tkfont.Font(family="Consolas", size=40, weight="bold")
        self.fuente_botones = tkfont.Font(family="Verdana", size=16, weight="bold")
        self.fuente_especial = tkfont.Font(family="Verdana", size=12, weight="bold")

        # --- Pantalla de visualización ---
        frame_pantalla = tk.Frame(ventana, bg=self.color_display_bg, bd=0, highlightthickness=1, highlightbackground="#333333")
        frame_pantalla.pack(padx=20, pady=(30, 20), fill="x")

        self.pantalla = tk.Entry(frame_pantalla, font=self.fuente_pantalla, bg=self.color_display_bg, 
                                 fg=self.color_text_num, borderwidth=0, justify="right", insertbackground=self.color_op)
        self.pantalla.pack(padx=15, pady=20, fill="x")

        # --- Contenedor de Botones ---
        self.frame_botones = tk.Frame(ventana, bg=self.color_bg)
        self.frame_botones.pack(padx=15, pady=10, fill="both", expand=True)

        self.crear_botones()

    def crear_boton_estilizado(self, texto, fila, col, command, bg_color, fg_color, c_span=1, r_span=1):
        btn = tk.Button(self.frame_botones, text=texto, font=self.fuente_botones,
                        bg=bg_color, fg=fg_color, activebackground="#444444",
                        activeforeground=fg_color, relief="flat", bd=0,
                        highlightthickness=0, command=command)
        
        btn.grid(row=fila, column=col, columnspan=c_span, rowspan=r_span, sticky="nsew", padx=6, pady=6)
        
        # Efecto Hover dinámico
        btn.bind("<Enter>", lambda e, b=btn, bc=bg_color: b.configure(bg=hover_color(bc)))
        btn.bind("<Leave>", lambda e, b=btn, bc=bg_color: b.configure(bg=bc))

    def crear_botones(self):
        # Configuración de proporciones
        for i in range(7): self.frame_botones.grid_rowconfigure(i, weight=1)
        for i in range(4): self.frame_botones.grid_columnconfigure(i, weight=1)

        # Definición de Botones Principales
        # (Texto, Fila, Columna, Color_Fondo, Color_Texto, ColSpan, RowSpan)
        b_config = [
            # Fila 0: Funciones y División
            ('C', 0, 0, self.color_bg_op, self.color_op, 1, 1),
            ('^', 0, 1, self.color_bg_op, self.color_op, 1, 1),
            ('√', 0, 2, self.color_bg_op, self.color_op, 1, 1),
            ('/', 0, 3, self.color_bg_op, self.color_op, 1, 1),

            # Fila 1: 7, 8, 9, Multiplicación
            ('7', 1, 0, self.color_bg_botones, self.color_text_num, 1, 1),
            ('8', 1, 1, self.color_bg_botones, self.color_text_num, 1, 1),
            ('9', 1, 2, self.color_bg_botones, self.color_text_num, 1, 1),
            ('*', 1, 3, self.color_bg_op, self.color_op, 1, 1),

            # Fila 2: 4, 5, 6, Resta
            ('4', 2, 0, self.color_bg_botones, self.color_text_num, 1, 1),
            ('5', 2, 1, self.color_bg_botones, self.color_text_num, 1, 1),
            ('6', 2, 2, self.color_bg_botones, self.color_text_num, 1, 1),
            ('-', 2, 3, self.color_bg_op, self.color_op, 1, 1),

            # Fila 3: 1, 2, 3, Suma
            ('1', 3, 0, self.color_bg_botones, self.color_text_num, 1, 1),
            ('2', 3, 1, self.color_bg_botones, self.color_text_num, 1, 1),
            ('3', 3, 2, self.color_bg_botones, self.color_text_num, 1, 1),
            ('+', 3, 3, self.color_bg_op, self.color_op, 1, 1),

            # Fila 4: 0, Punto, Igual
            ('0', 4, 0, self.color_bg_botones, self.color_text_num, 2, 1),
            ('.', 4, 2, self.color_bg_botones, self.color_text_num, 1, 1),
            ('=', 4, 3, self.color_op, self.color_bg, 1, 1), # Fondo Naranja, Texto Negro

            # Fila 5: Trigonométricas
            ('sin', 5, 0, self.color_bg_op, self.color_op, 1, 1),
            ('cos', 5, 1, self.color_bg_op, self.color_op, 1, 1),
            ('tan', 5, 2, self.color_bg_op, self.color_op, 2, 1) # Tangente más ancha
        ]

        for txt, r, c, bg, fg, cs, rs in b_config:
            if txt == '=': cmd = self.operacion_igual
            elif txt == 'C': cmd = self.operacion_clear
            elif txt in ['sin', 'cos', 'tan']: cmd = lambda t=txt: self.operacion_trig(t)
            else: cmd = lambda t=txt: self.click_num_op(t)

            self.crear_boton_estilizado(txt, r, c, cmd, bg, fg, cs, rs)

        # --- Botón de Herramientas Especiales (Naranja sobre Negro) ---
        btn_esp = tk.Button(self.ventana, text="✦ HERRAMIENTAS ESPECIALES ✦", font=self.fuente_especial,
                            bg=self.color_bg, fg=self.color_op, activebackground="#222222",
                            activeforeground=self.color_op, relief="flat", bd=0, pady=15,
                            command=self.menu_especial)
        btn_esp.pack(padx=20, pady=(15, 30), fill="x")
        
        # Efecto Hover especial (borde naranja al entrar)
        btn_esp.bind("<Enter>", lambda e, b=btn_esp: b.configure(highlightthickness=1, highlightbackground=self.color_op))
        btn_esp.bind("<Leave>", lambda e, b=btn_esp: b.configure(highlightthickness=0))

    # --- Lógica de la Calculadora ---

    def click_num_op(self, valor):
        self.pantalla.insert(tk.END, valor)

    def operacion_clear(self):
        self.pantalla.delete(0, tk.END)

    def operacion_igual(self):
        try:
            expr = self.pantalla.get().replace('^', '**').replace('√', 'math.sqrt')
            res = eval(expr)
            self.operacion_clear()
            if isinstance(res, float) and res.is_integer(): res = int(res)
            self.pantalla.insert(tk.END, str(res))
        except ZeroDivisionError:
            self.operacion_clear()
            messagebox.showerror("Nox Error", "No se puede dividir por cero.")
        except:
            self.operacion_clear()
            messagebox.showerror("Nox Error", "Operación inválida.")

    def operacion_trig(self, func):
        try:
            v = float(self.pantalla.get())
            rad = math.radians(v)
            if func == 'sin': res = math.sin(rad)
            elif func == 'cos': res = math.cos(rad)
            elif func == 'tan': res = math.tan(rad)
            
            self.operacion_clear()
            self.pantalla.insert(tk.END, str(round(res, 6)))
        except: 
            messagebox.showerror("Nox Error", "Ingresa un número (grados) primero.")

    # --- Menú Especial ---

    def menu_especial(self):
        opciones = ("Nox Tools - Selecciona una opción:\n\n"
                    "1. 🌡️ Fahrenheit a Celsius\n"
                    "2. 📏 Conversor cm/m/km\n"
                    "3. 💰 Descuento\n"
                    "4. ⚖️ IMC (Índice Masa Corporal)\n"
                    "5. ⏱️ Segundos a Tiempo Completo")
        
        eleccion = simpledialog.askinteger("Menú Nox", opciones + "\n\nIngresa el número:")

        if eleccion == 1:
            f = simpledialog.askfloat("F a C", "Grados Fahrenheit:")
            if f is not None: messagebox.showinfo("Nox Responde", f"{f}°F son {(f-32)*5/9:.2f}°C")
        
        elif eleccion == 2:
            c = simpledialog.askfloat("Conversor", "Cantidad:")
            u = simpledialog.askstring("Unidad", "Unidad origen (cm, m, km):").lower()
            f_conv = {'cm': 1, 'm': 100, 'km': 100000}
            if u in f_conv:
                base = c * f_conv[u]
                msg = f"{c}{u} equivale a:\n\n📏 {base:.6g} cm\n📏 {base/100:.6g} m\n📏 {base/100000:.6g} km"
                messagebox.showinfo("Nox Responde", msg)
            else: messagebox.showwarning("Atención", "Unidad no válida.")
        
        elif eleccion == 3:
            m = simpledialog.askfloat("Dcto", "Monto Base:")
            d = simpledialog.askfloat("Dcto", "% Descuento:")
            if d is not None and m is not None:
                if d <= 100 and d >= 0: 
                    dcto = m * (d/100)
                    messagebox.showinfo("Nox Responde", f"Monto: ${m}\nDto ({d}%): -${dcto:.2f}\n\nTotal: ${m-dcto:.2f}")
                else: messagebox.showwarning("Atención", "Porcentaje inválido.")
        
        elif eleccion == 4:
            p = simpledialog.askfloat("IMC", "Peso (kg):")
            a = simpledialog.askfloat("IMC", "Altura (metros):")
            if p and a: 
                imc = p / (a**2)
                r = "Bajo peso" if imc < 18.5 else "Normal" if imc < 25 else "Sobrepeso" if imc < 30 else "Obesidad"
                messagebox.showinfo("Nox Responde", f"Tu IMC es: {imc:.2f}\nClasificación: {r}")

        elif eleccion == 5:
            s = simpledialog.askinteger("Tiempo", "Segundos Totales:")
            if s is not None and s >= 0:
                d = s // 86400; s %= 86400
                h = s // 3600; s %= 3600
                m = s // 60; seg = s % 60
                res = f"⏱️ {d} días\n⏱️ {h} horas\n⏱️ {m} minutos\n⏱️ {seg} segundos"
                messagebox.showinfo("Nox Responde", res)
            elif s is not None: messagebox.showwarning("Atención", "Ingresa un valor positivo.")

# Función auxiliar para calcular colores de hover (aclara un poco el gris o el naranja)
def hover_color(hex_color):
    hex_color = hex_color.lstrip('#')
    rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    # Aclara el color para el efecto hover
    new_rgb = tuple(min(255, int(c * 1.3 + 10)) for c in rgb)
    return '#%02x%02x%02x' % new_rgb

if __name__ == "__main__":
    root = tk.Tk()
    CalculadoraNegraNaranja(root)
    root.mainloop()