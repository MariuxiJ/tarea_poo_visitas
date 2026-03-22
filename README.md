# Sistema de Registro de Visitantes 

Este proyecto es una aplicación de escritorio desarrollada en **Python** utilizando la librería **Tkinter**. Permite gestionar el ingreso de personas a una oficina mediante un sistema CRUD modular.

## 👤 Estudiante
* **Mariuxi Shingre** - *Aplicación CRUD Modular – Sistema de Registro de Visitantes*

---

## Arquitectura del Proyecto (Obligatorio)

El sistema sigue una **Arquitectura Modular por Capas** para separar la lógica de los datos de la interfaz visual:

* **`modelos/`**: Contiene la clase `Visitante` con sus atributos (Cédula, Nombre, Motivo) debidamente encapsulados.
* **`servicios/`**: Contiene la lógica de negocio (`VisitaServicio`). Gestiona la lista de visitantes en memoria y las operaciones CRUD.
* **`ui/`**: Contiene la interfaz gráfica (`AppTkinter`). Implementa **Inyección de Dependencias** al recibir el servicio en su constructor.
* **`main.py`**: Punto de entrada que inicializa y arranca la aplicación.

---

## Funcionalidades

1.  **Registrar:** Permite guardar un nuevo visitante con validación de campos.
2.  **Validación de Cédula:** El sistema verifica que la cédula sea estrictamente numérica.
3.  **Visualización:** Tabla dinámica creada con `ttk.Treeview`.
4.  **Eliminar:** Borra registros seleccionados directamente desde la tabla.
5.  **Limpiar:** Botón para vaciar los campos del formulario rápidamente.