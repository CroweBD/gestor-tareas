from django.db import models


class Proyecto(models.Model):
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    creado_en   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

    def total_tareas(self):
        return self.tarea_set.count()

    def tareas_completadas(self):
        return self.tarea_set.filter(completada=True).count()

    def porcentaje(self):
        total = self.total_tareas()
        if total == 0:
            return 0
        return int((self.tareas_completadas() / total) * 100)

    class Meta:
        ordering = ["-creado_en"]
        verbose_name = "Proyecto"
        verbose_name_plural = "Proyectos"


class Tarea(models.Model):

    PRIORIDAD_CHOICES = [
        ("baja",   "Baja"),
        ("media",  "Media"),
        ("alta",   "Alta"),
    ]

    proyecto    = models.ForeignKey(Proyecto, on_delete=models.CASCADE)
    titulo      = models.CharField(max_length=300)
    descripcion = models.TextField(blank=True)
    prioridad   = models.CharField(max_length=10, choices=PRIORIDAD_CHOICES, default="media")
    completada  = models.BooleanField(default=False)
    creada_en   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ["completada", "-prioridad", "creada_en"]
        verbose_name = "Tarea"
        verbose_name_plural = "Tareas"
