<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import axios from 'axios'

// Importación de tus componentes estructurados
import Hero from './components/Hero.vue'
import Significado from './components/Significado.vue'
import MenuTratamientos from './components/MenuTratamientos.vue'
import Contacto from './components/Contacto.vue'
import Filosofia from './components/Filosofia.vue'

// Estado global de la aplicación
const listaServicios = ref([])
const mostrarModal = ref(false)
const servicioSeleccionado = ref(null)
const reservaExitosa = ref(false)
const codigoReserva = ref('')

// NUEVAS VARIABLES PARA LA DISPONIBILIDAD DINÁMICA
const listaHorarios = ref([])
const cargandoHorarios = ref(false)

const formulario = ref({
  nombre: '',
  telefono: '',
  email: '',
  fecha: '',
  hora: ''
})

// Calcular fecha mínima permitida para el calendario
const fechaMinima = computed(() => {
  const hoy = new Date()
  const yyyy = hoy.getFullYear()
  let mm = hoy.getMonth() + 1
  let dd = hoy.getDate()

  if (mm < 10) mm = '0' + mm
  if (dd < 10) dd = '0' + dd

  return `${yyyy}-${mm}-${dd}`
})

// Convierte la fecha 'YYYY-MM-DD' a un formato elegante en español
const fechaFormateada = computed(() => {
  if (!formulario.value.fecha) return ''
  
  // Dividimos el string para evitar problemas de zonas horarias en los navegadores
  const [año, mes, día] = formulario.value.fecha.split('-')
  const fechaObjeto = new Date(año, mes - 1, día)
  
  // OPCIÓN A: "30 de mayo de 2026" (Súper elegante para el Spa)
  return new Intl.DateTimeFormat('es-ES', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  }).format(fechaObjeto)

  /* // OPCIÓN B: Por si prefieres el clásico corto "30/05/2026", descomenta esto:
  return new Intl.DateTimeFormat('es-ES').format(fechaObjeto)
  */
})

// VIGILANTE (watch): Cada vez que el cliente cambie la fecha del calendario, 
// llamamos automáticamente a Python para traer las horas libres de ese día.
watch(() => formulario.value.fecha, async (nuevaFecha) => {
  if (!nuevaFecha) {
    listaHorarios.value = []
    return
  }
  
  cargandoHorarios.value = true
  formulario.value.hora = '' // Limpiamos la hora que estuviera marcada antes
  
  try {
    const respuesta = await axios.get('http://127.0.0.1:5000/api/disponibilidad', {
      params: { fecha: nuevaFecha }
    })
    listaHorarios.value = respuesta.data
  } catch (error) {
    console.error("Error al consultar la disponibilidad con el backend:", error)
  } finally {
    cargandoHorarios.value = false
  }
})

// Petición al backend en Python para traer los servicios de SQLite
const cargarServicios = async () => {
  try {
    const respuesta = await axios.get('http://127.0.0.1:5000/api/servicios')
    listaServicios.value = respuesta.data
  } catch (error) {
    console.error("Error al conectar con el backend:", error)
  }
}

// Abrir modal capturando el servicio que le manda el hijo
const abrirFormulario = (servicio) => {
  servicioSeleccionado.value = servicio
  mostrarModal.value = true
}

const cerrarModal = () => {
  mostrarModal.value = false
  reservaExitosa.value = false // Limpiamos el estado de éxito
  codigoReserva.value = ''
  formulario.value = { nombre: '', telefono: '', email: '', fecha: '', hora: '' }
  listaHorarios.value = []
}

// Enviar datos validados a Python
const enviarReserva = async () => {
  const regexTelefono = /^[0-9]{9,13}$/
  if (!regexTelefono.test(formulario.value.telefono)) {
    alert("Por favor, introduce un número de teléfono válido (solo números, mínimo 9 dígitos).")
    return
  }

  if (formulario.value.email) {
    const regexEmail = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}$/
    if (!regexEmail.test(formulario.value.email)) {
      alert("Por favor, introduce un correo electrónico válido (ejemplo: nombre@gmail.com).")
      return
    }
  }

  try {
    const datosParaEnviar = {
      nombre: formulario.value.nombre,
      telefono: formulario.value.telefono,
      email: formulario.value.email,
      fecha: formulario.value.fecha,
      hora: formulario.value.hora,
      servicio_id: servicioSeleccionado.value.id
    }

    const respuesta = await axios.post('http://127.0.0.1:5000/api/reservar', datosParaEnviar)

    if (respuesta.data.status === 'success') {
      codigoReserva.value = `#RM-${respuesta.data.reserva_id}`
      reservaExitosa.value = true
    }
  } catch (error) {
    alert("Hubo un error al guardar tu reserva. Revisa los datos.")
    console.error(error)
  }
}

onMounted(() => {
  cargarServicios()
})
</script>

<template>
  <div class="app-container">
    
    <Hero />
    
    <Significado />

    <Filosofia />
    
    <MenuTratamientos 
      :lista-servicios="listaServicios" 
      @seleccionar-servicio="abrirFormulario" 
    />

    <div v-if="mostrarModal" class="modal-overlay">
      <div class="modal-content">
        
        <div v-if="reservaExitosa" class="pantalla-exito animate-fade-in">
          <div class="icono-exito">✓</div>
          <h3 class="exito-titulo">¡Reserva Confirmada!</h3>
          <p class="exito-texto">Gracias por confiar en <strong>Yim Lamai</strong>. Hemos reservado tu hueco con éxito.</p>
          
          <div class="tarjeta-codigo">
            <span class="codigo-etiqueta">Tu Código de Cita</span>
            <span class="codigo-valor">{{ codigoReserva }}</span>
          </div>

          <p class="exito-recordatorio">Te esperamos el <strong>{{ fechaFormateada }}</strong> a las <strong>{{ formulario.hora }}h</strong>.</p>
          
          <button @click="cerrarModal" class="btn-entendido">Entendido</button>
        </div>

        <div v-else>
          <h3 class="modal-title">Reserva Express</h3>
          <p class="modal-subtitle">Tratamiento: <strong>{{ servicioSeleccionado?.nombre }}</strong> ({{ servicioSeleccionado?.duracion }} min)</p>

          <form @submit.prevent="enviarReserva" class="modal-form">
            <div>
              <label class="form-label">Nombre Completo *</label>
              <input
                v-model="formulario.nombre"
                type="text" required class="form-input"
                autocomplete="name"
                placeholder="Tu nombre"
              />
            </div>

            <div class="form-row-doble">
              <div>
                <label class="form-label">Teléfono de Contacto *</label>
                <input v-model="formulario.telefono" type="tel" inputmode="numeric" required class="form-input" autocomplete="tel" placeholder="Tu teléfono"/>
              </div>
              <div>
                <label class="form-label">Correo Electrónico</label>
                <input 
                  v-model="formulario.email"
                  type="email"
                  name="email"
                  class="form-input"
                  autocomplete="email"
                  placeholder="Tu email (opcional)"
                />
              </div>
            </div>

            <div>
              <label class="form-label">Selecciona la Fecha *</label>
              <input v-model="formulario.fecha" :min="fechaMinima" type="date" required class="form-input-fecha">
            </div>

            <div class="seccion-horarios">
              <label class="form-label">Horarios disponibles *</label>
              
              <div v-if="!formulario.fecha" class="estado-previo-horas">
                Por favor, elige una fecha para consultar las horas libres.
              </div>

              <div v-else-if="cargandoHorarios" class="texto-carga">
                Consultando agenda zen...
              </div>

              <div v-else class="grid-horarios">
                <button
                  v-for="bloque in listaHorarios"
                  :key="bloque.hora"
                  type="button"
                  :disabled="!bloque.disponible"
                  :class="['btn-hora-slot', { 'activo': formulario.hora === bloque.hora }]"
                  @click="formulario.hora = bloque.hora"
                >
                  <span class="slot-hora-texto">{{ bloque.hora }}</span>
                  <span class="slot-estado-texto">{{ bloque.disponible ? 'Libre' : 'Ocupado' }}</span>
                </button>
              </div>
              <input type="hidden" v-model="formulario.hora" required />
            </div>

            <div class="form-botones">
              <button type="button" @click="cerrarModal" class="btn-cancelar">Cancelar</button>
              <button type="submit" :disabled="!formulario.hora" class="btn-confirmar">Confirmar Reserva</button>
            </div>
          </form>
        </div>

      </div>
    </div>

    <Contacto />

  </div>
</template>

<style scoped>
.app-container {
  background-color: var(--color-fondo-oscuro);
  min-height: 100vh;
  font-family: 'Segoe UI', sans-serif;
  padding-bottom: 60px;
  width: 100%;
  margin: 0;
}

/* Estilos del Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.8);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(4px);
}

.modal-content {
  background-color: var(--color-tarjeta-oscura); /* 👈 AHORA USA TU COLOR ZEN MÁS CLARO */
  border: 1px solid rgba(255, 223, 175, 0.15);
  padding: 30px;
  border-radius: 6px;
  width: 95%;
  max-width: 500px; /* Un pelín más ancho para acomodar bien las horas */
  box-shadow: 0 20px 40px rgba(0,0,0,0.6);
  box-sizing: border-box;
}

.modal-title {
  color: var(--color-dorado-top);
  margin: 0 0 5px 0;
  font-size: 1.6rem;
  letter-spacing: 1px;
  font-weight: 400;
}

.modal-subtitle {
  margin: 0 0 25px 0;
  color: var(--color-crema);
  opacity: 0.7;
  font-size: 0.95rem;
}

.modal-form {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.form-label {
  display: block;
  font-size: 0.8rem;
  color: var(--color-dorado-top);
  margin-bottom: 6px;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.form-input, .form-input-fecha {
  width: 100%;
  padding: 12px;
  background-color: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255, 223, 175, 0.15);
  border-radius: 4px;
  color: var(--color-crema);
  box-sizing: border-box;
  font-size: 0.95rem;
}

.form-input:focus, .form-input-fecha:focus {
  outline: none;
  border-color: var(--color-dorado-bottom);
}

.form-row-doble {
  display: grid;
  grid-template-columns: 1.2fr 1fr; /* Más espacio para el teléfono */
  gap: 15px;
}

/* NUEVOS ESTILOS PARA LA REJILLA DE HORAS */
.seccion-horarios {
  margin-top: 5px;
}

.texto-carga {
  color: var(--color-texto-suave);
  font-style: italic;
  font-size: 0.9rem;
  padding: 10px 0;
}

.grid-horarios {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  margin-top: 8px;
}

.btn-hora-slot {
  background-color: rgba(0, 0, 0, 0.25);
  border: 1px solid rgba(255, 223, 175, 0.1);
  color: var(--color-crema);
  padding: 10px 4px;
  border-radius: 4px;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
  transition: all 0.2s ease;
}

.btn-hora-slot:hover:not(:disabled) {
  border-color: var(--color-dorado-bottom);
  background-color: rgba(255, 223, 175, 0.05);
}

.btn-hora-slot.activo {
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  border-color: transparent;
  font-weight: 600;
}

.btn-hora-slot:disabled {
  background-color: rgba(0, 0, 0, 0.4);
  border-color: transparent;
  color: var(--color-texto-suave);
  opacity: 0.2;
  cursor: not-allowed;
}

.slot-hora-texto {
  font-size: 0.95rem;
}

/* Tarjeta activa / inactiva */
.slot-estado-texto {
  font-size: 0.6rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  opacity: 0.6;
}

.btn-hora-slot.activo .slot-estado-texto {
  color: var(--color-fondo-oscuro);
  opacity: 0.9;
}

.form-botones {
  display: flex;
  gap: 12px;
  margin-top: 15px;
}

.btn-cancelar {
  flex: 1;
  background-color: rgba(255, 255, 255, 0.03);
  color: var(--color-crema);
  border: 1px solid rgba(255, 255, 255, 0.08);
  padding: 12px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: background-color 0.2s;
}

.btn-cancelar:hover {
  background-color: rgba(255, 255, 255, 0.08);
}

.btn-confirmar {
  flex: 1;
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  border: none;
  padding: 12px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  transition: opacity 0.2s;
}

.btn-confirmar:hover:not(:disabled) {
  opacity: 0.9;
}

.btn-confirmar:disabled {
  background: #2a2a2a;
  color: #555;
  cursor: not-allowed;
}

/* Estilos para el estado previo de las horas */
.estado-previo-horas {
  border: 1px dashed rgba(255, 223, 175, 0.15);
  color: var(--color-texto-suave);
  opacity: 0.5;
  padding: 20px;
  text-align: center;
  font-size: 0.9rem;
  border-radius: 4px;
  background-color: rgba(0, 0, 0, 0.1);
}

/* Diseño de la Pantalla de Éxito Premium */
.pantalla-exito {
  text-align: center;
  padding: 10px 0;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.icono-exito {
  width: 60px;
  height: 60px;
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  font-size: 2rem;
  border-radius: 50%;
  display: flex;
  justify-content: center;
  align-items: center;
  margin-bottom: 20px;
  font-weight: bold;
  box-shadow: 0 4px 15px rgba(230, 198, 135, 0.3);
}

.exito-titulo {
  color: var(--color-crema);
  font-size: 1.6rem;
  margin: 0 0 10px 0;
  font-weight: 400;
  letter-spacing: 0.5px;
}

.exito-texto {
  color: var(--color-crema);
  opacity: 0.8;
  font-size: 0.95rem;
  line-height: 1.5;
  margin: 0 0 25px 0;
}

.tarjeta-codigo {
  background-color: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255, 223, 175, 0.2);
  padding: 15px;
  border-radius: 6px;
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: 5px;
  margin-bottom: 20px;
  box-sizing: border-box;
}

.codigo-etiqueta {
  font-size: 0.75rem;
  color: var(--color-dorado-top);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.codigo-valor {
  font-size: 1.4rem;
  color: var(--color-crema);
  font-weight: 600;
  letter-spacing: 1.5px;
}

.exito-recordatorio {
  color: var(--color-dorado-bottom);
  font-size: 0.95rem;
  margin-bottom: 25px;
}

.btn-entendido {
  width: 100%;
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  border: none;
  padding: 13px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  transition: opacity 0.2s;
}

.btn-entendido:hover {
  opacity: 0.9;
}

/* Animación sutil de aparición */
.animate-fade-in {
  animation: fadeIn 0.4s ease forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>