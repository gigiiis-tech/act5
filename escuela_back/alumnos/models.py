from django.db import models

class Grupo(models.Model):
    nombre = models.CharField(max_length=10)
    semestre = models.IntegerField()

    def __str__(self):
        return self.nombre

class Alumno(models.Model):
    grupo = models.ForeignKey(Grupo, on_delete=models.PROTECT)
    matricula = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=80)
    fecha_nacimiento = models.DateField()

    def __str__(self):
        return f"{self.apellidos} {self.nombre}"

class Materia(models.Model):
    nombre = models.CharField(max_length=60)

    def __str__(self):
        return self.nombre

class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.PROTECT)
    materia = models.ForeignKey(Materia, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.alumno} - {self.materia}"

class Calificacion(models.Model):
    inscripcion = models.ForeignKey(Inscripcion, on_delete=models.PROTECT)
    parcial = models.IntegerField()
    valor = models.DecimalField(max_digits=4, decimal_places=2)

    def __str__(self):
        return f"{self.inscripcion} (Parcial {self.parcial}): {self.valor}"

    from django.db import models

class Grupo(models.Model):
    nombre = models.CharField(max_length=10)
    semestre = models.IntegerField()

    def __str__(self):
        return self.nombre

class Alumno(models.Model):
    grupo = models.ForeignKey(Grupo, on_delete=models.PROTECT)
    matricula = models.CharField(
        max_length=15,
        unique=True,
        error_messages={'unique': 'Esta matrícula ya existe.'},
    )
    nombre = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=80)
    fecha_nacimiento = models.DateField()

    def __str__(self):
        return f"{self.apellidos} {self.nombre}"

class Materia(models.Model):
    nombre = models.CharField(max_length=60)

    def __str__(self):
        return self.nombre

class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.PROTECT)
    materia = models.ForeignKey(Materia, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.alumno} - {self.materia}"

class Calificacion(models.Model):
    inscripcion = models.ForeignKey(Inscripcion, on_delete=models.PROTECT)
    parcial = models.IntegerField()
    valor = models.DecimalField(max_digits=4, decimal_places=2)

    def __str__(self):
        return f"{self.inscripcion} (Parcial {self.parcial}): {self.valor}"