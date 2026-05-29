<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

// Importación de tus componentes estructurados
import Hero from './components/Hero.vue'
import Significado from './components/Significado.vue'
import MenuTratamientos from './components/MenuTratamientos.vue' // 👈 NUEVO COMPONENTE
import Contacto from './components/Contacto.vue'
import Filosofia from './components/Filosofia.vue'

// Estado global de la aplicación
const listaServicios = ref([])
const mostrarModal = ref(false)
const servicioSeleccionado = ref(null)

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
  formulario.value = { nombre: '', telefono: '', email: '', fecha: '', hora: '' }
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
      alert(`¡Reserva confirmada con éxito!\nCódigo de reserva: #RM-${respuesta.data.reserva_id}`)
      cerrarModal()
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
        
        <h3 class="modal-title">Reserva Express</h3>
        <p class="modal-subtitle">Tratamiento: <strong>{{ servicioSeleccionado?.nombre }}</strong> ({{ servicioSeleccionado?.duracion }} min)</p>

        <form @submit.prevent="enviarReserva" class="modal-form">
          <div>
            <label class="form-label">Nombre Completo *</label>
            <input v-model="formulario.nombre" type="text" required class="form-input">
          </div>

          <div>
            <label class="form-label">Teléfono de Contacto *</label>
            <input v-model="formulario.telefono" type="text" inputmode="numeric" required class="form-input">
          </div>

          <div>
            <label class="form-label">Correo Electrónico (Opcional)</label>
            <input v-model="formulario.email" type="email" name="email" autocomplete="email" class="form-input">
          </div>

          <div class="form-row-doble">
            <div>
              <label class="form-label">Fecha *</label>
              <input v-model="formulario.fecha" :min="fechaMinima" type="date" required class="form-input">
            </div>
            <div>
              <label class="form-label">Hora *</label>
              <select v-model="formulario.hora" required class="form-input select-hora">
                <option value="" disabled selected>Selecciona...</option>
                <option value="10:00">10:00</option>
                <option value="10:30">10:30</option>
                <option value="11:00">11:00</option>
                <option value="11:30">11:30</option>
                <option value="12:00">12:00</option>
                <option value="12:30">12:30</option>
                <option value="13:00">13:00</option>
                <option value="13:30">13:30</option>
                <option value="16:00">16:00</option>
                <option value="16:30">16:30</option>
                <option value="17:00">17:00</option>
                <option value="17:30">17:30</option>
                <option value="18:00">18:00</option>
                <option value="18:30">18:30</option>
                <option value="19:00">19:00</option>
                <option value="19:30">19:30</option>
              </select>
            </div>
          </div>

          <div class="form-botones">
            <button type="button" @click="cerrarModal" class="btn-cancelar">
              Cancelar
            </button>
            <button type="submit" class="btn-confirmar">
              Confirmar Reserva
            </button>
          </div>
        </form>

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
  background-color: rgba(0, 0, 0, 0.75);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(3px);
}

.modal-content {
  background-color: #3f2211;
  border: 1px solid var(--color-dorado-bottom);
  padding: 30px;
  border-radius: 8px;
  width: 90%;
  max-width: 450px;
  box-shadow: 0 15px 35px rgba(0,0,0,0.5);
  box-sizing: border-box;
}

.modal-title {
  color: var(--color-dorado-top);
  margin: 0 0 5px 0;
  font-size: 1.5rem;
  letter-spacing: 1px;
}

.modal-subtitle {
  margin: 0 0 25px 0;
  color: var(--color-crema);
  opacity: 0.7;
  font-size: 0.9rem;
}

.modal-form {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.form-label {
  display: block;
  font-size: 0.85rem;
  color: var(--color-dorado-top);
  margin-bottom: 5px;
  font-weight: 500;
  letter-spacing: 0.5px;
}

.form-input {
  width: 100%;
  padding: 11px;
  background-color: rgba(0, 0, 0, 0.2);
  border: 1px solid rgba(255, 223, 175, 0.2);
  border-radius: 4px;
  color: var(--color-crema);
  box-sizing: border-box;
  font-size: 0.95rem;
}

.form-input:focus {
  outline: none;
  border-color: var(--color-dorado-bottom);
}

.select-hora {
  height: 43px;
  background-color: #27140a;
}

.form-row-doble {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.form-botones {
  display: flex;
  gap: 12px;
  margin-top: 20px;
}

.btn-cancelar {
  flex: 1;
  background-color: rgba(255, 255, 255, 0.05);
  color: var(--color-crema);
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 12px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: background-color 0.2s;
}

.btn-cancelar:hover {
  background-color: rgba(255, 255, 255, 0.1);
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

.btn-confirmar:hover {
  opacity: 0.9;
}
</style>