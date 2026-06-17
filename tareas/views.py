from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Proyecto, Tarea
from .forms import ProyectoForm, TareaForm


# ---- proyectos ----

def lista_proyectos(request):
    proyectos = Proyecto.objects.all()
    return render(request, "tareas/lista_proyectos.html", {"proyectos": proyectos})


def crear_proyecto(request):
    if request.method == "POST":
        form = ProyectoForm(request.POST)
        if form.is_valid():
            proyecto = form.save()
            messages.success(request, f'Proyecto "{proyecto.nombre}" creado.')
            return redirect("detalle_proyecto", pk=proyecto.pk)
    else:
        form = ProyectoForm()
    return render(request, "tareas/form_proyecto.html", {"form": form, "titulo": "Nuevo proyecto"})


def editar_proyecto(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)
    if request.method == "POST":
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
            messages.success(request, "Proyecto actualizado.")
            return redirect("detalle_proyecto", pk=proyecto.pk)
    else:
        form = ProyectoForm(instance=proyecto)
    return render(request, "tareas/form_proyecto.html", {"form": form, "titulo": "Editar proyecto", "proyecto": proyecto})


def eliminar_proyecto(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)
    if request.method == "POST":
        nombre = proyecto.nombre
        proyecto.delete()
        messages.success(request, f'Proyecto "{nombre}" eliminado.')
        return redirect("lista_proyectos")
    return render(request, "tareas/confirmar_eliminar.html", {"objeto": proyecto, "tipo": "proyecto"})


def detalle_proyecto(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)
    tareas   = proyecto.tarea_set.all()
    form     = TareaForm()
    return render(request, "tareas/detalle_proyecto.html", {
        "proyecto": proyecto,
        "tareas": tareas,
        "form": form,
    })


# ---- tareas ----

def crear_tarea(request, proyecto_pk):
    proyecto = get_object_or_404(Proyecto, pk=proyecto_pk)
    if request.method == "POST":
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)
            tarea.proyecto = proyecto
            tarea.save()
            messages.success(request, "Tarea agregada.")
    return redirect("detalle_proyecto", pk=proyecto_pk)


def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == "POST":
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            messages.success(request, "Tarea actualizada.")
            return redirect("detalle_proyecto", pk=tarea.proyecto.pk)
    else:
        form = TareaForm(instance=tarea)
    return render(request, "tareas/form_tarea.html", {"form": form, "tarea": tarea})


def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    proyecto_pk = tarea.proyecto.pk
    if request.method == "POST":
        tarea.delete()
        messages.success(request, "Tarea eliminada.")
        return redirect("detalle_proyecto", pk=proyecto_pk)
    return render(request, "tareas/confirmar_eliminar.html", {"objeto": tarea, "tipo": "tarea"})


def toggle_tarea(request, pk):
    """marca o desmarca una tarea como completada"""
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada
    tarea.save()
    return redirect("detalle_proyecto", pk=tarea.proyecto.pk)
