# Gestor de Tareas

App web hecha con Django para organizar proyectos y sus tareas. Cada proyecto tiene su lista de tareas con prioridad, y puedes marcarlas como completadas conforme avanzas.

Lo hice para practicar Django y tener algo funcional que mostrar, no solo un "hola mundo".

---

## Vista previa

![preview](assets/preview.png)

---

## Qué puedes hacer

- Crear, editar y eliminar proyectos
- Agregar tareas a cada proyecto
- Asignar prioridad a las tareas (alta, media, baja)
- Marcar tareas como completadas con un clic
- Ver el porcentaje de avance de cada proyecto

---

## Requisitos

```
Python 3.8 o superior
Django 4.x
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## Cómo correrlo

```bash
# 1. Aplicar las migraciones (crea la base de datos)
python manage.py migrate

# 2. Correr el servidor
python manage.py runserver
```

Abrir en el navegador:

```
http://localhost:8000
```

---

## Estructura del proyecto

```
gestor_tareas/
├── gestor_tareas/       # configuración principal
│   ├── settings.py
│   └── urls.py
├── tareas/              # app principal
│   ├── models.py        # Proyecto y Tarea
│   ├── views.py         # lógica de cada pantalla
│   ├── forms.py         # formularios
│   ├── urls.py          # rutas
│   └── templates/       # HTML
├── manage.py
└── requirements.txt
```

---

## Tecnologías

- Python 3
- Django — framework web
- SQLite — base de datos (incluida, no hay que instalar nada)
- Bootstrap 5 — diseño de la interfaz

---

## Autor

Omar Gómez — [omargomezbd@gmail.com](mailto:omargomezbd@gmail.com)
