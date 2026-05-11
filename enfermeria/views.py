from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from datetime import date, datetime
from .models import Estudiante, VisitaEnfermeria, ItemInventario, PerfilEnfermera
from .forms import RegistroForm, EstudianteForm, VisitaForm, InventarioForm


def inicio_redirect(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    if request.method == 'POST':
        username = request.POST.get('usuario', '')
        password = request.POST.get('contrasena', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Usuario o contraseña incorrectos.'
    return render(request, 'login.html', {'error': error})


def registro_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = RegistroForm()
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Cuenta creada exitosamente!')
            return redirect('dashboard')
    return render(request, 'registro.html', {'form': form})


@login_required
def dashboard(request):
    hoy = date.today()
    visitas_hoy = VisitaEnfermeria.objects.filter(fecha=hoy).count()
    alertas_inventario = ItemInventario.objects.filter(cantidad_actual__lte=models_cantidad_minima()).count()
    alertas_inv_count = sum(1 for item in ItemInventario.objects.all() if item.stock_bajo)
    total_estudiantes = Estudiante.objects.count()
    visitas_recientes = VisitaEnfermeria.objects.select_related('estudiante').order_by('-fecha', '-hora')[:5]
    context = {
        'visitas_hoy': visitas_hoy,
        'alertas_inventario': alertas_inv_count,
        'total_estudiantes': total_estudiantes,
        'visitas_recientes': visitas_recientes,
        'hoy': hoy,
    }
    return render(request, 'dashboard.html', context)


def models_cantidad_minima():
    return 0


@login_required
def estudiantes_lista(request):
    q = request.GET.get('q', '')
    estudiantes = Estudiante.objects.all()
    if q:
        estudiantes = estudiantes.filter(
            Q(nombre_completo__icontains=q) | Q(grado__icontains=q)
        )
    visitas_hoy = VisitaEnfermeria.objects.filter(fecha=date.today()).select_related('estudiante')
    visitas_hoy_ids = {v.estudiante_id: v for v in visitas_hoy}
    context = {
        'estudiantes': estudiantes,
        'visitas_hoy_ids': visitas_hoy_ids,
        'q': q,
    }
    return render(request, 'estudiantes_lista.html', context)


@login_required
def estudiante_nuevo(request):
    form = EstudianteForm()
    if request.method == 'POST':
        form = EstudianteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante agregado exitosamente.')
            return redirect('estudiantes_lista')
    return render(request, 'estudiante_form.html', {'form': form, 'titulo': 'Añadir Nuevo Estudiante'})


@login_required
def estudiante_detalle(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    visitas = estudiante.visitas.order_by('-fecha', '-hora')
    tab = request.GET.get('tab', 'personal')
    context = {
        'estudiante': estudiante,
        'visitas': visitas,
        'tab': tab,
    }
    return render(request, 'estudiante_detalle.html', context)


@login_required
def estudiante_editar(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    form = EstudianteForm(instance=estudiante)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, request.FILES, instance=estudiante)
        if form.is_valid():
            form.save()
            messages.success(request, 'Datos guardados correctamente.')
            return redirect('estudiante_detalle', pk=pk)
    return render(request, 'estudiante_form.html', {'form': form, 'titulo': 'Editar Estudiante', 'estudiante': estudiante})


@login_required
def estudiante_eliminar(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()
        messages.success(request, 'Estudiante eliminado.')
        return redirect('estudiantes_lista')
    return render(request, 'confirmar_eliminar.html', {'objeto': estudiante, 'tipo': 'estudiante'})


@login_required
def visitas_lista(request):
    q = request.GET.get('q', '')
    visitas = VisitaEnfermeria.objects.select_related('estudiante').all()
    if q:
        visitas = visitas.filter(
            Q(estudiante__nombre_completo__icontains=q) |
            Q(motivo__icontains=q) |
            Q(estado__icontains=q)
        )
    return render(request, 'visitas_lista.html', {'visitas': visitas, 'q': q})


@login_required
def visita_nueva(request):
    form = VisitaForm(initial={'fecha': date.today(), 'hora': datetime.now().strftime('%H:%M')})
    if request.method == 'POST':
        form = VisitaForm(request.POST)
        if form.is_valid():
            visita = form.save(commit=False)
            visita.atendido_por = request.user
            visita.save()
            messages.success(request, 'Visita registrada exitosamente.')
            return redirect('visitas_lista')
    return render(request, 'visita_form.html', {'form': form, 'titulo': 'Nueva Visita'})


@login_required
def visita_editar(request, pk):
    visita = get_object_or_404(VisitaEnfermeria, pk=pk)
    form = VisitaForm(instance=visita)
    if request.method == 'POST':
        form = VisitaForm(request.POST, instance=visita)
        if form.is_valid():
            form.save()
            messages.success(request, 'Visita actualizada.')
            return redirect('visitas_lista')
    return render(request, 'visita_form.html', {'form': form, 'titulo': 'Editar Visita', 'visita': visita})


@login_required
def calendario(request):
    hoy = date.today()
    visitas_mes = VisitaEnfermeria.objects.filter(
        fecha__year=hoy.year, fecha__month=hoy.month
    ).select_related('estudiante').order_by('fecha', 'hora')
    return render(request, 'calendario.html', {'visitas_mes': visitas_mes, 'hoy': hoy})


@login_required
def inventario(request):
    items = ItemInventario.objects.all()
    alertas = [i for i in items if i.stock_bajo]
    return render(request, 'inventario.html', {'items': items, 'alertas': alertas})


@login_required
def inventario_nuevo(request):
    form = InventarioForm()
    if request.method == 'POST':
        form = InventarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ítem agregado al inventario.')
            return redirect('inventario')
    return render(request, 'inventario_form.html', {'form': form, 'titulo': 'Nuevo Ítem'})


@login_required
def inventario_editar(request, pk):
    item = get_object_or_404(ItemInventario, pk=pk)
    form = InventarioForm(instance=item)
    if request.method == 'POST':
        form = InventarioForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ítem actualizado.')
            return redirect('inventario')
    return render(request, 'inventario_form.html', {'form': form, 'titulo': 'Editar Ítem', 'item': item})


@login_required
def reportes(request):
    from django.db.models import Count
    from datetime import timedelta
    import json

    hoy = date.today()
    hace_30 = hoy - timedelta(days=30)
    hace_60 = hoy - timedelta(days=60)

    visitas = VisitaEnfermeria.objects.select_related('estudiante').order_by('-fecha', '-hora')
    visitas_mes = visitas.filter(fecha__gte=hace_30)
    visitas_mes_anterior = visitas.filter(fecha__gte=hace_60, fecha__lt=hace_30)

    # --- Motivos este mes vs mes anterior ---
    motivos_mes = dict(visitas_mes.values_list('motivo').annotate(c=Count('id')).order_by('-c'))
    motivos_anterior = dict(visitas_mes_anterior.values_list('motivo').annotate(c=Count('id')))

    todos_motivos = list(dict(
        VisitaEnfermeria.objects.values_list('motivo').annotate(c=Count('id')).order_by('-c')
    ).keys())

    motivos_labels = json.dumps(todos_motivos)
    motivos_data_mes = json.dumps([motivos_mes.get(m, 0) for m in todos_motivos])
    motivos_data_anterior = json.dumps([motivos_anterior.get(m, 0) for m in todos_motivos])

    # --- Estados este mes ---
    estados_qs = visitas_mes.values('estado').annotate(c=Count('id')).order_by('-c')
    estados_labels = json.dumps([e['estado'] for e in estados_qs])
    estados_data   = json.dumps([e['c'] for e in estados_qs])
    estados_display = {
        'atendido': 'Atendido', 'emergencia': 'Emergencia',
        'en_espera': 'En Espera', 'en_casa': 'En Casa', 'no_atendido': 'No Atendido'
    }
    estados_labels_display = json.dumps([estados_display.get(e['estado'], e['estado']) for e in estados_qs])

    # --- Visitas por día (últimos 30 días) ---
    dias = [(hoy - timedelta(days=i)) for i in range(29, -1, -1)]
    visitas_por_dia_qs = dict(
        visitas_mes.values_list('fecha').annotate(c=Count('id'))
    )
    dias_labels = json.dumps([d.strftime('%d/%m') for d in dias])
    dias_data   = json.dumps([visitas_por_dia_qs.get(d, 0) for d in dias])

    # --- Grados más frecuentes ---
    grados_qs = visitas_mes.values('estudiante__grado').annotate(c=Count('id')).order_by('-c')[:8]
    grados_labels = json.dumps([g['estudiante__grado'] for g in grados_qs])
    grados_data   = json.dumps([g['c'] for g in grados_qs])

    # --- KPIs ---
    total_mes = visitas_mes.count()
    total_anterior = visitas_mes_anterior.count()
    delta_visitas = total_mes - total_anterior

    emergencias_mes = visitas_mes.filter(estado='emergencia').count()
    motivo_top = todos_motivos[0] if todos_motivos else '—'
    motivo_top_count = motivos_mes.get(motivo_top, 0)

    # Incremento del motivo top
    motivo_top_anterior = motivos_anterior.get(motivo_top, 0)
    delta_motivo = motivo_top_count - motivo_top_anterior

    context = {
        'visitas': visitas,
        'visitas_mes': visitas_mes,
        # KPIs
        'total_mes': total_mes,
        'delta_visitas': delta_visitas,
        'emergencias_mes': emergencias_mes,
        'motivo_top': motivo_top,
        'motivo_top_count': motivo_top_count,
        'delta_motivo': delta_motivo,
        # Gráficas
        'motivos_labels': motivos_labels,
        'motivos_data_mes': motivos_data_mes,
        'motivos_data_anterior': motivos_data_anterior,
        'estados_labels': estados_labels,
        'estados_labels_display': estados_labels_display,
        'estados_data': estados_data,
        'dias_labels': dias_labels,
        'dias_data': dias_data,
        'grados_labels': grados_labels,
        'grados_data': grados_data,
    }
    return render(request, 'reportes.html', context)


@login_required
def enviar_reporte(request, visita_pk):
    visita = get_object_or_404(VisitaEnfermeria, pk=visita_pk)
    visita.reporte_enviado = True
    visita.save()
    messages.success(request, f'Reporte de {visita.estudiante.nombre_completo} marcado como enviado.')
    return redirect('reportes')


@login_required
def perfil(request):
    perfil_obj, _ = PerfilEnfermera.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        request.user.first_name = request.POST.get('nombre', request.user.first_name)
        request.user.email = request.POST.get('email', request.user.email)
        request.user.save()
        perfil_obj.telefono = request.POST.get('telefono', perfil_obj.telefono)
        perfil_obj.institucion = request.POST.get('institucion', perfil_obj.institucion)
        if 'foto' in request.FILES:
            perfil_obj.foto = request.FILES['foto']
        perfil_obj.save()
        messages.success(request, 'Perfil actualizado.')
        return redirect('perfil')
    return render(request, 'perfil.html', {'perfil': perfil_obj})


@login_required
def ajustes(request):
    return render(request, 'ajustes.html')


@login_required
def historia_clinica_print(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    visitas = estudiante.visitas.order_by('-fecha', '-hora')
    urgencia = request.GET.get('urgencia', False)

    try:
        perfil_obj = request.user.perfil
        institucion = perfil_obj.institucion
    except Exception:
        institucion = 'Corazón Escolar'

    enfermera = request.user.get_full_name() or request.user.username

    context = {
        'estudiante': estudiante,
        'visitas': visitas,
        'urgencia': urgencia,
        'enfermera': enfermera,
        'institucion': institucion,
        'fecha_emision': date.today().strftime('%d/%m/%Y'),
        'request': request,
    }
    return render(request, 'historia_clinica_print.html', context)
