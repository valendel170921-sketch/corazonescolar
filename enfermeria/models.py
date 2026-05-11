from django.db import models
from django.contrib.auth.models import User


class Estudiante(models.Model):
    GRADOS = [
        ('Preescolar', 'Preescolar'),
        ('1°', '1° Primaria'),
        ('2°', '2° Primaria'),
        ('3°', '3° Primaria'),
        ('4°', '4° Primaria'),
        ('5°', '5° Primaria'),
        ('6°', '6° Bachillerato'),
        ('7°', '7° Bachillerato'),
        ('8°', '8° Bachillerato'),
        ('9°', '9° Bachillerato'),
        ('10°', '10° Bachillerato'),
        ('11°', '11° Bachillerato'),
    ]
    nombre_completo = models.CharField(max_length=200)
    fecha_nacimiento = models.DateField()
    edad = models.PositiveIntegerField(blank=True, null=True)
    tarjeta_identidad = models.CharField(max_length=20, blank=True)
    grado = models.CharField(max_length=20, choices=GRADOS)
    direccion = models.CharField(max_length=300, blank=True)
    email = models.EmailField(blank=True)
    foto = models.ImageField(upload_to='fotos_estudiantes/', blank=True, null=True)
    # Datos padres/tutores
    nombre_tutor = models.CharField(max_length=200, blank=True)
    telefono_tutor = models.CharField(max_length=20, blank=True)
    email_tutor = models.EmailField(blank=True)
    parentesco_tutor = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nombre_completo} - {self.grado}"

    class Meta:
        verbose_name = 'Estudiante'
        verbose_name_plural = 'Estudiantes'
        ordering = ['nombre_completo']


class VisitaEnfermeria(models.Model):
    ESTADOS = [
        ('atendido', 'Atendido'),
        ('emergencia', 'Emergencia'),
        ('en_espera', 'En Espera'),
        ('en_casa', 'En Casa'),
        ('no_atendido', 'No Atendido'),
    ]
    MOTIVOS = [
        ('Cólicos', 'Cólicos'),
        ('Dolor de cabeza', 'Dolor de cabeza'),
        ('Fiebre', 'Fiebre'),
        ('Caída / Golpe', 'Caída / Golpe'),
        ('Dolor de estómago', 'Dolor de estómago'),
        ('Herida', 'Herida'),
        ('Mareo', 'Mareo'),
        ('Vómito', 'Vómito'),
        ('Alergia', 'Alergia'),
        ('Otro', 'Otro'),
    ]
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='visitas')
    fecha = models.DateField()
    hora = models.TimeField()
    motivo = models.CharField(max_length=100, choices=MOTIVOS)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='en_espera')
    observaciones = models.TextField(blank=True)
    reporte_enviado = models.BooleanField(default=False)
    atendido_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.estudiante.nombre_completo} - {self.fecha} - {self.motivo}"

    class Meta:
        verbose_name = 'Visita de Enfermería'
        verbose_name_plural = 'Visitas de Enfermería'
        ordering = ['-fecha', '-hora']


class ItemInventario(models.Model):
    CATEGORIAS = [
        ('medicamento', 'Medicamento'),
        ('material', 'Material de curación'),
        ('equipo', 'Equipo médico'),
        ('otro', 'Otro'),
    ]
    nombre = models.CharField(max_length=200)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    cantidad_actual = models.PositiveIntegerField(default=0)
    cantidad_minima = models.PositiveIntegerField(default=5)
    unidad = models.CharField(max_length=50, default='unidades')
    descripcion = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def stock_bajo(self):
        return self.cantidad_actual <= self.cantidad_minima

    def __str__(self):
        return f"{self.nombre} ({self.cantidad_actual} {self.unidad})"

    class Meta:
        verbose_name = 'Item de Inventario'
        verbose_name_plural = 'Inventario'
        ordering = ['nombre']


class PerfilEnfermera(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    telefono = models.CharField(max_length=20, blank=True)
    institucion = models.CharField(max_length=200, blank=True, default='Corazón Escolar')
    foto = models.ImageField(upload_to='perfiles/', blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.user.get_full_name() or self.user.username}"
