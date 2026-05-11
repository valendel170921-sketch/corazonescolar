from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from enfermeria import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio_redirect, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', views.registro_view, name='registro'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('estudiantes/', views.estudiantes_lista, name='estudiantes_lista'),
    path('estudiantes/nuevo/', views.estudiante_nuevo, name='estudiante_nuevo'),
    path('estudiantes/<int:pk>/', views.estudiante_detalle, name='estudiante_detalle'),
    path('estudiantes/<int:pk>/editar/', views.estudiante_editar, name='estudiante_editar'),
    path('estudiantes/<int:pk>/historia-clinica/', views.historia_clinica_print, name='historia_clinica_print'),
    path('estudiantes/<int:pk>/eliminar/', views.estudiante_eliminar, name='estudiante_eliminar'),
    path('visitas/', views.visitas_lista, name='visitas_lista'),
    path('visitas/nueva/', views.visita_nueva, name='visita_nueva'),
    path('visitas/<int:pk>/editar/', views.visita_editar, name='visita_editar'),
    path('calendario/', views.calendario, name='calendario'),
    path('inventario/', views.inventario, name='inventario'),
    path('inventario/nuevo/', views.inventario_nuevo, name='inventario_nuevo'),
    path('inventario/<int:pk>/editar/', views.inventario_editar, name='inventario_editar'),
    path('reportes/', views.reportes, name='reportes'),
    path('reportes/enviar/<int:visita_pk>/', views.enviar_reporte, name='enviar_reporte'),
    path('perfil/', views.perfil, name='perfil'),
    path('ajustes/', views.ajustes, name='ajustes'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
