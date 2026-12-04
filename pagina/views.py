from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Tarea

def lista_tareas(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo", "").strip()
        if titulo:
            Tarea.objects.create(
                titulo=titulo,
                descripcion=request.POST.get("descripcion", "")
            )
        return redirect("lista_tareas")

    tareas = Tarea.objects.all()
    return render(request, "pagina/lista.html", {"tareas": tareas})

@require_POST
def alternar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada
    tarea.save()
    return redirect("lista_tareas")

@require_POST
def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.delete()
    return redirect("lista_tareas")