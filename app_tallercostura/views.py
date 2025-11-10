
from django.shortcuts import render, redirect, get_object_or_404

from .models import Alumno
from django.urls import reverse
from django.utils import timezone
from .models import Clase
from .models import Inscripcion



def inicio_tallercostura(request):

    return render(request, 'inicio.html')



def agregar_alumno(request):

    if request.method == 'POST':

        nombre = request.POST['nombre']

        apellido = request.POST['apellido']

        correo = request.POST['correo']

        telefono = request.POST['telefono']

        direccion = request.POST['direccion']

        fecha_nacimiento = request.POST['fecha_nacimiento']

        Alumno.objects.create(

            nombre=nombre,

            apellido=apellido,

            correo=correo,

            telefono=telefono,

            direccion=direccion,

            fecha_nacimiento=fecha_nacimiento

        )

        return redirect('ver_alumno')

    return render(request, 'alumno/agregar_alumno.html')



def ver_alumno(request):

    alumnos = Alumno.objects.all()

    return render(request, 'alumno/ver_alumno.html', {'alumnos': alumnos})



def actualizar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    return render(request, 'alumno/actualizar_alumno.html', {'alumno': alumno})

# 👉 Procesar el envío del formulario y actualizar en la base de datos
def realizar_actualizacion_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)

    if request.method == 'POST':
        alumno.nombre = request.POST.get('nombre')
        alumno.apellido = request.POST.get('apellido')
        alumno.correo = request.POST.get('correo')
        alumno.telefono = request.POST.get('telefono')
        alumno.direccion = request.POST.get('direccion')
        alumno.fecha_nacimiento = request.POST.get('fecha_nacimiento')

        # ✅ NO modificar fecha_registro, se deja igual
        alumno.save()

        return redirect('ver_alumno')

    # Si entra por GET, redirige al formulario de nuevo
    return render(request, 'alumno/actualizar_alumno.html', {'alumno': alumno})


def borrar_alumno(request, id):

    alumno = get_object_or_404(Alumno, id=id)

    if request.method == 'POST':

        alumno.delete()

        return redirect('ver_alumno')

    return render(request, 'alumno/borrar_alumno.html', {'alumno': alumno})
        
        #clase 

from django.shortcuts import render, redirect, get_object_or_404
from .models import Clase

# 🧾 Ver lista de clases
def ver_clase(request):
    clases = Clase.objects.all()
    return render(request, 'clase/ver_clase.html', {'clases': clases})

# ➕ Agregar nueva clase
def agregar_clase(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        nivel = request.POST.get('nivel')
        fecha_inicio = request.POST.get('fecha_inicio')
        fecha_fin = request.POST.get('fecha_fin')
        duracion_horas = request.POST.get('duracion_horas')
        cupo_maximo = request.POST.get('cupo_maximo')

        Clase.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            nivel=nivel,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            duracion_horas=duracion_horas,
            cupo_maximo=cupo_maximo
        )
        return redirect('ver_clase')

    return render(request, 'clase/agregar_clase.html')

# ✏️ Actualizar clase
def actualizar_clase(request, id):
    clase = get_object_or_404(Clase, id=id)
    if request.method == 'POST':
        clase.nombre = request.POST.get('nombre')
        clase.descripcion = request.POST.get('descripcion')
        clase.nivel = request.POST.get('nivel')
        clase.fecha_inicio = request.POST.get('fecha_inicio')
        clase.fecha_fin = request.POST.get('fecha_fin')
        clase.duracion_horas = request.POST.get('duracion_horas')
        clase.cupo_maximo = request.POST.get('cupo_maximo')
        clase.save()
        return redirect('ver_clase')
    return render(request, 'clase/actualizar_clase.html', {'clase': clase})

# ❌ Borrar clase
def borrar_clase(request, id):
    clase = get_object_or_404(Clase, id=id)
    clase.delete()
    return redirect('ver_clase')

#views para inscripcion 

def agregar_inscripcion(request):
        if request.method == 'POST':
            alumno_id = request.POST.get('alumno')
            clase_id = request.POST.get('clase')
        metodo_pago = request.POST.get('metodo_pago')
        monto_pagado = request.POST.get('monto_pagado')
        estado = request.POST.get('estado')
        observaciones = request.POST.get('observaciones')


        alumno = get_object_or_404(Alumno, id=alumno_id)
        clase = get_object_or_404(Clase, id=clase_id)


        Inscripcion.objects.create(
        alumno=alumno,
        clase=clase,
        metodo_pago=metodo_pago,
        monto_pagado=monto_pagado,
        estado=estado,
observaciones=observaciones
)
        return redirect('ver_inscripcion')


# GET -> mostrar formulario con combos
def agregar_inscripcion(request):
    if request.method == 'POST':
        alumno_id = request.POST.get('alumno')
        clase_id = request.POST.get('clase')
        metodo_pago = request.POST.get('metodo_pago')
        monto_pagado = request.POST.get('monto_pagado')
        estado = request.POST.get('estado')
        observaciones = request.POST.get('observaciones')

        alumno = get_object_or_404(Alumno, id=alumno_id)
        clase = get_object_or_404(Clase, id=clase_id)

        Inscripcion.objects.create(
            alumno=alumno,
            clase=clase,
            metodo_pago=metodo_pago,
            monto_pagado=monto_pagado,
            estado=estado,
            observaciones=observaciones
        )
        return redirect('ver_inscripcion')

    # GET -> mostrar formulario con combos
    alumnos = Alumno.objects.all().order_by('nombre', 'apellido')
    clases = Clase.objects.all().order_by('nombre')
    return render(request, 'inscripcion/agregar_inscripcion.html', {'alumnos': alumnos, 'clases': clases})




# Ver todas las inscripciones (tabla)
def ver_inscripcion(request):
    inscripciones = Inscripcion.objects.select_related('alumno', 'clase').all().order_by('-fecha_inscripcion')
    return render(request, 'inscripcion/ver_inscripcion.html', {'inscripciones': inscripciones})




# Mostrar formulario para actualizar (seleccionado por id)
def actualizar_inscripcion(request, pk):
    inscripcion = get_object_or_404(Inscripcion, id=pk)
    alumnos = Alumno.objects.all().order_by('nombre', 'apellido')
    clases = Clase.objects.all().order_by('nombre')
    return render(request, 'inscripcion/actualizar_inscripcion.html', {'inscripcion': inscripcion, 'alumnos': alumnos, 'clases': clases})




# Procesar actualización
def realizar_actualizacion_inscripcion(request, pk):
    inscripcion = get_object_or_404(Inscripcion, id=pk)
    if request.method == 'POST':
        alumno_id = request.POST.get('alumno')
        clase_id = request.POST.get('clase')
        inscripcion.metodo_pago = request.POST.get('metodo_pago')
        inscripcion.monto_pagado = request.POST.get('monto_pagado')
        inscripcion.estado = request.POST.get('estado')
        inscripcion.observaciones = request.POST.get('observaciones')

        # actualizar relaciones
        inscripcion.alumno = get_object_or_404(Alumno, id=alumno_id)
        inscripcion.clase = get_object_or_404(Clase, id=clase_id)

        inscripcion.save()
        return redirect('ver_inscripcion')

    return render(request, 'inscripcion/actualizar_inscripcion.html', {'inscripcion': inscripcion})




# Borrar inscripción (confirmación + POST)
def borrar_inscripcion(request, pk):
    inscripcion = get_object_or_404(Inscripcion, id=pk)
    if request.method == 'POST':
        inscripcion.delete()
        return redirect('ver_inscripcion')
    return render(request, 'inscripcion/borrar_inscripcion.html', {'inscripcion': inscripcion})


