<template>
  <main class="menu-container">
    <h2 class="menu-title">Nuestro Menú de Tratamientos</h2>

    <div class="grid-servicios">
      <div v-for="masaje in masajesAgrupados" :key="masaje.nombre" class="tarjeta-servicio">
        
        <div>
          <h3 class="servicio-nombre">{{ masaje.nombre }}</h3>
          <p class="servicio-descripcion">{{ masaje.descripcion }}</p>
        </div>

        <div class="contenedor-selectores-tiempo">
          <span class="detalle-etiqueta">Selecciona la duración:</span>
          <div class="botones-tiempo-grupo">
            <button 
              v-for="variante in masaje.variantes" 
              :key="variante.id"
              :class="['btn-tiempo-opcion', { 'activo': tiempoSeleccionado(masaje.nombre) === variante.duracion }]"
              @click="seleccionarTiempo(masaje.nombre, variante.duracion)"
            >
              {{ variante.duracion }} min
            </button>
          </div>
        </div>

        <div class="servicio-detalles">
          <div>
            <span class="detalle-etiqueta">Duración</span>
            <span class="detalle-valor">{{ obtenerVarianteActual(masaje).duracion }} min</span>
          </div>
          <div style="text-align: right;">
            <span class="detalle-etiqueta">Precio</span>
            <span class="detalle-precio">{{ obtenerVarianteActual(masaje).precio }}€</span>
          </div>
        </div>

        <button @click="solicitarReserva(obtenerVarianteActual(masaje))" class="btn-reservar">
          Reservar Cita
        </button>
      </div>
    </div>
  </main>
</template>

<script setup>
import { computed, ref, watch } from 'vue'

// 1. Recibimos la lista plana de Python
const props = defineProps({
  listaServicios: {
    type: Array,
    required: true
  }
})

const emit = defineEmits(['seleccionar-servicio'])

// 2. Diccionario reactivo para guardar qué tiempo está seleccionado en cada masaje
// Ejemplo: { 'Masaje Tradicional Tailandés': 60 }
const tiemposSeleccionados = ref({})

// 3. PROPIEDAD COMPUTADA: Agrupa los masajes repetidos por su nombre
const masajesAgrupados = computed(() => {
  const grupos = {}
  
  props.listaServicios.forEach(servicio => {
    if (!grupos[servicio.nombre]) {
      grupos[servicio.nombre] = {
        nombre: servicio.nombre,
        descripcion: servicio.descripcion,
        variantes: []
      }
    }
    grupos[servicio.nombre].variantes.push({
      id: servicio.id,
      duracion: servicio.duracion,
      precio: servicio.precio
    })
  })

  // Ordenamos las variantes de menor a mayor tiempo (60 min antes que 90 min)
  Object.values(grupos).forEach(masaje => {
    masaje.variantes.sort((a, b) => a.duracion - b.duracion)
  })

  return Object.values(grupos)
})

// Inicializa el tiempo por defecto (el más corto) cuando se cargan los masajes
watch(masajesAgrupados, (nuevosMasajes) => {
  nuevosMasajes.forEach(masaje => {
    if (!tiemposSeleccionados.value[masaje.nombre] && masaje.variantes.length > 0) {
      tiemposSeleccionados.value[masaje.nombre] = typeof masaje.variantes[0].duracion === 'string' 
        ? parseInt(masaje.variantes[0].duracion) 
        : { ...masaje.variantes[0] }.duracion;
    }
  })
}, { immediate: true })

// Auxiliares para controlar la selección en la interfaz
const tiempoSeleccionado = (nombreMasaje) => {
  return tiemposSeleccionados.value[nombreMasaje]
}

const seleccionarTiempo = (nombreMasaje, duracion) => {
  tiemposSeleccionados.value[nombreMasaje] = duracion
}

// Devuelve el objeto {id, duracion, precio} que corresponde al tiempo activo en la tarjeta
const obtenerVarianteActual = (masaje) => {
  const tiempoActivo = tiemposSeleccionados.value[masaje.nombre]
  const variante = masaje.variantes.find(v => v.duracion === tiempoActivo)
  return variante || masaje.variantes[0] || { id: null, duracion: 0, precio: 0 }
}

const solicitarReserva = (servicioVariante) => {
  // Buscamos el servicio original completo para enviárselo a App.vue
  const servicioCompleto = props.listaServicios.find(s => s.id === servicioVariante.id)
  if (servicioCompleto) {
    emit('seleccionar-servicio', servicioCompleto)
  }
}
</script>

<style scoped>
.menu-container {
  max-width: 1000px;
  margin: 60px auto;
  padding: 0 20px;
}

.menu-title {
  text-align: center;
  font-size: 2.2rem;
  letter-spacing: 4px;
  text-transform: uppercase;
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 5px;
  font-weight: 400;
}

.grid-servicios {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 30px;
  margin-top: 40px;
}

.tarjeta-servicio {
  background-color: var(--color-tarjeta-oscura); /* Antes tenía un rgba traslúcido */
  border-radius: 4px;
  border: 1px solid rgba(255, 223, 175, 0.08); /* Hilo de oro sutil */
  padding: 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}

.tarjeta-servicio:hover {
  transform: translateY(-5px);
  border-color: var(--color-dorado-bottom);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.3);
}

.servicio-nombre {
  margin: 0;
  color: var(--color-dorado-top);
  font-size: 1.3rem;
  font-weight: 400;
  letter-spacing: 1px;
}

.servicio-descripcion {
  color: var(--color-crema);
  opacity: 0.85;
  font-size: 0.95rem;
  line-height: 1.6;
  margin: 12px 0 20px 0;
  min-height: 70px; /* Mantiene las tarjetas alineadas si un texto es más corto */
}

/* NUEVOS ESTILOS PARA LOS BOTONES DE TIEMPO */
.contenedor-selectores-tiempo {
  margin-bottom: 20px;
  text-align: left;
}

.botones-tiempo-grupo {
  display: flex;
  gap: 10px;
  margin-top: 8px;
}

.btn-tiempo-opcion {
  flex: 1;
  background-color: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 223, 175, 0.2);
  color: var(--color-crema);
  padding: 8px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.2s ease;
}

.btn-tiempo-opcion:hover {
  background-color: rgba(255, 223, 175, 0.1);
  border-color: var(--color-dorado-bottom);
}

.btn-tiempo-opcion.activo {
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  border-color: transparent;
  font-weight: 600;
}

.servicio-detalles {
  border-top: 1px solid rgba(255, 223, 175, 0.15);
  padding-top: 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.detalle-etiqueta {
  display: block;
  color: var(--color-texto-suave);
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.detalle-valor {
  color: var(--color-crema);
  font-weight: 500;
}

.detalle-precio {
  color: var(--color-dorado-bottom);
  font-size: 1.4rem;
  font-weight: 600;
}

.btn-reservar {
  margin-top: 20px;
  background-color: transparent;
  color: var(--color-dorado-top);
  border: 1px solid var(--color-dorado-bottom);
  padding: 12px;
  border-radius: 4px;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 1px;
  cursor: pointer;
  width: 100%;
  transition: all 0.2s ease;
}

.btn-reservar:hover {
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  border-color: transparent;
}
</style>