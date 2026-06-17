from django.urls import path
from . import views

urlpatterns = [
    # proyectos
    path("",                              views.lista_proyectos,  name="lista_proyectos"),
    path("nuevo/",                        views.crear_proyecto,   name="crear_proyecto"),
    path("<int:pk>/",                     views.detalle_proyecto, name="detalle_proyecto"),
    path("<int:pk>/editar/",              views.editar_proyecto,  name="editar_proyecto"),
    path("<int:pk>/eliminar/",            views.eliminar_proyecto,name="eliminar_proyecto"),

    # tareas
    path("<int:proyecto_pk>/tarea/nueva/",views.crear_tarea,      name="crear_tarea"),
    path("tarea/<int:pk>/editar/",        views.editar_tarea,     name="editar_tarea"),
    path("tarea/<int:pk>/eliminar/",      views.eliminar_tarea,   name="eliminar_tarea"),
    path("tarea/<int:pk>/toggle/",        views.toggle_tarea,     name="toggle_tarea"),
]
