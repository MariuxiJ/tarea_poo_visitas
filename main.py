import tkinter as tk
from servicios.visita_servicio import VisitaServicio
from ui.app_tkinter import AppTkinter

def main():
    # 1. Crear la raíz de la aplicación
    root = tk.Tk()
    
    # 2. Inicializar el servicio (Cerebro)
    servicio_logic = VisitaServicio()
    
    # 3. Inicializar la UI 
    AppTkinter(root, servicio_logic)
    
    # 4. Iniciar el bucle principal
    root.mainloop()

if __name__ == "__main__":
    main()