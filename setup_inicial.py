#!/usr/bin/env python
"""
Script de configuración inicial para Corazón Escolar - Blue Nova
Ejecutar después de instalar Django:
    python setup_inicial.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'corazon_escolar.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.contrib.auth.models import User
from enfermeria.models import Estudiante, VisitaEnfermeria, ItemInventario, PerfilEnfermera
from datetime import date, time

print("🏥 Configurando Corazón Escolar - Blue Nova Enfermería...")

# Crear superusuario administrador
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@bluenova.edu.co', 'admin123')
    admin.first_name = 'Administrador'
    admin.save()
    PerfilEnfermera.objects.create(user=admin, institucion='Colegio Blue Nova', telefono='3001234567')
    print("✅ Superusuario creado: admin / admin123")

# Crear enfermera de prueba
if not User.objects.filter(username='jennifer@enfcali.edu.co').exists():
    jennifer = User.objects.create_user(
        username='jennifer@enfcali.edu.co',
        email='jennifer@enfcali.edu.co',
        password='jennifer123',
        first_name='Jennifer García'
    )
    PerfilEnfermera.objects.create(user=jennifer, institucion='Corazón Escolar', telefono='3109876543')
    print("✅ Enfermera de prueba creada: jennifer@enfcali.edu.co / jennifer123")

# Crear estudiantes de ejemplo
estudiantes_data = [
    {'nombre_completo': 'Ana Sofía Castro Jiménez', 'fecha_nacimiento': date(2015, 3, 20), 'edad': 10, 'grado': '5°', 'tarjeta_identidad': '1148856992', 'direccion': 'Calle 45 #12-20 Barrio Los Alpes', 'email': 'anaSof@gmail.com', 'nombre_tutor': 'María Castro', 'telefono_tutor': '3001112233', 'email_tutor': 'maria.castro@gmail.com', 'parentesco_tutor': 'Madre'},
    {'nombre_completo': 'Juan José Restrepo Díaz', 'fecha_nacimiento': date(2014, 7, 15), 'edad': 11, 'grado': '6°', 'tarjeta_identidad': '1148857001', 'direccion': 'Carrera 30 #5-10 Barrio El Prado', 'email': '', 'nombre_tutor': 'Carlos Restrepo', 'telefono_tutor': '3154445566', 'email_tutor': 'carlos.r@gmail.com', 'parentesco_tutor': 'Padre'},
    {'nombre_completo': 'Valentina Gómez Sánchez', 'fecha_nacimiento': date(2016, 1, 8), 'edad': 9, 'grado': '4°', 'tarjeta_identidad': '1148857100', 'direccion': 'Calle 12 #34-56 Barrio Miraflores', 'email': '', 'nombre_tutor': 'Laura Sánchez', 'telefono_tutor': '3207778899', 'email_tutor': 'laura.s@gmail.com', 'parentesco_tutor': 'Madre'},
    {'nombre_completo': 'Mateo Hernández López', 'fecha_nacimiento': date(2013, 9, 22), 'edad': 12, 'grado': '7°', 'tarjeta_identidad': '1148857200', 'direccion': 'Avenida 6 #20-15 Centro', 'email': '', 'nombre_tutor': 'Pedro Hernández', 'telefono_tutor': '3008889900', 'email_tutor': 'pedro.h@gmail.com', 'parentesco_tutor': 'Padre'},
    {'nombre_completo': 'Isabella Moreno Vargas', 'fecha_nacimiento': date(2017, 5, 30), 'edad': 8, 'grado': '3°', 'tarjeta_identidad': '1148857300', 'direccion': 'Calle 72 #8-45 Barrio Normandía', 'email': '', 'nombre_tutor': 'Gloria Vargas', 'telefono_tutor': '3143332211', 'email_tutor': 'gloria.v@gmail.com', 'parentesco_tutor': 'Madre'},
]

for data in estudiantes_data:
    if not Estudiante.objects.filter(tarjeta_identidad=data['tarjeta_identidad']).exists():
        Estudiante.objects.create(**data)

print(f"✅ {Estudiante.objects.count()} estudiantes en la base de datos")

# Crear visitas de ejemplo
if VisitaEnfermeria.objects.count() == 0:
    estudiantes = list(Estudiante.objects.all())
    visitas_data = [
        {'estudiante': estudiantes[0], 'fecha': date.today(), 'hora': time(8, 30), 'motivo': 'Dolor de cabeza', 'estado': 'atendido', 'observaciones': 'Se le dio acetaminofén. Mejoró y regresó a clase.'},
        {'estudiante': estudiantes[1], 'fecha': date.today(), 'hora': time(10, 15), 'motivo': 'Cólicos', 'estado': 'en_espera', 'observaciones': 'Esperando a que pasen los cólicos.'},
        {'estudiante': estudiantes[2], 'fecha': date.today(), 'hora': time(11, 40), 'motivo': 'Caída / Golpe', 'estado': 'emergencia', 'observaciones': 'Se cayó en el recreo. Pequeña herida en la rodilla, se desinfectó.'},
        {'estudiante': estudiantes[3], 'fecha': date(2024, 11, 5), 'hora': time(8, 13), 'motivo': 'Fiebre', 'estado': 'no_atendido', 'observaciones': 'Se llamó a los padres para recogerlo.'},
        {'estudiante': estudiantes[4], 'fecha': date(2024, 11, 12), 'hora': time(13, 0), 'motivo': 'Mareo', 'estado': 'en_casa', 'observaciones': 'Se fue a casa con los padres.'},
    ]
    enfermera = User.objects.get(username='jennifer@enfcali.edu.co')
    for data in visitas_data:
        VisitaEnfermeria.objects.create(**data, atendido_por=enfermera)
    print(f"✅ {VisitaEnfermeria.objects.count()} visitas de ejemplo creadas")

# Crear inventario de ejemplo
if ItemInventario.objects.count() == 0:
    inventario_data = [
        {'nombre': 'Acetaminofén 500mg', 'categoria': 'medicamento', 'cantidad_actual': 45, 'cantidad_minima': 20, 'unidad': 'tabletas', 'descripcion': 'Analgésico y antipirético'},
        {'nombre': 'Ibuprofeno 200mg', 'categoria': 'medicamento', 'cantidad_actual': 8, 'cantidad_minima': 15, 'unidad': 'tabletas', 'descripcion': 'Antiinflamatorio'},
        {'nombre': 'Gasas estériles', 'categoria': 'material', 'cantidad_actual': 30, 'cantidad_minima': 20, 'unidad': 'paquetes', 'descripcion': '10x10 cm'},
        {'nombre': 'Vendas elásticas', 'categoria': 'material', 'cantidad_actual': 3, 'cantidad_minima': 10, 'unidad': 'rollos', 'descripcion': '5cm x 4m'},
        {'nombre': 'Alcohol antiséptico 70%', 'categoria': 'material', 'cantidad_actual': 2, 'cantidad_minima': 5, 'unidad': 'frascos 500ml', 'descripcion': 'Para desinfección'},
        {'nombre': 'Termómetro digital', 'categoria': 'equipo', 'cantidad_actual': 3, 'cantidad_minima': 2, 'unidad': 'unidades', 'descripcion': 'Termómetro axilar'},
        {'nombre': 'Tensiómetro', 'categoria': 'equipo', 'cantidad_actual': 1, 'cantidad_minima': 1, 'unidad': 'unidades', 'descripcion': 'Para medir presión arterial'},
        {'nombre': 'Curitas / Banditas', 'categoria': 'material', 'cantidad_actual': 4, 'cantidad_minima': 20, 'unidad': 'cajas', 'descripcion': 'Varios tamaños'},
        {'nombre': 'Guantes desechables', 'categoria': 'material', 'cantidad_actual': 25, 'cantidad_minima': 10, 'unidad': 'pares', 'descripcion': 'Talla M'},
        {'nombre': 'Sales de rehidratación', 'categoria': 'medicamento', 'cantidad_actual': 12, 'cantidad_minima': 10, 'unidad': 'sobres', 'descripcion': 'Para deshidratación leve'},
    ]
    for data in inventario_data:
        ItemInventario.objects.create(**data)
    print(f"✅ {ItemInventario.objects.count()} ítems de inventario creados")

alertas = sum(1 for i in ItemInventario.objects.all() if i.stock_bajo)
print(f"\n{'='*50}")
print("🎉 ¡Configuración completada!")
print(f"{'='*50}")
print(f"📊 Estudiantes: {Estudiante.objects.count()}")
print(f"🏥 Visitas: {VisitaEnfermeria.objects.count()}")
print(f"📦 Inventario: {ItemInventario.objects.count()} ítems ({alertas} con stock bajo)")
print(f"\n🔑 CREDENCIALES DE ACCESO:")
print(f"   Enfermera: jennifer@enfcali.edu.co / jennifer123")
print(f"   Admin:     admin / admin123")
print(f"\n🚀 Para iniciar el servidor:")
print(f"   python manage.py runserver")
print(f"   Abre: http://127.0.0.1:8000")
