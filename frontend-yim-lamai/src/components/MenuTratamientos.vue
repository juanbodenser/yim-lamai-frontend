<template>
  <main class="menu-container">
    <h2 class="menu-title">Nuestro Menú de Tratamientos</h2>

    <div class="grid-servicios">
      <div v-for="servicio in listaServicios" :key="servicio.id" class="tarjeta-servicio">
        <div>
          <h3 class="servicio-nombre">{{ servicio.nombre }}</h3>
          <p class="servicio-descripcion">{{ servicio.descripcion }}</p>
        </div>

        <div class="servicio-detalles">
          <div>
            <span class="detalle-etiqueta">Duración</span>
            <span class="detalle-valor">{{ servicio.duracion }} min</span>
          </div>
          <div style="text-align: right;">
            <span class="detalle-etiqueta">Precio</span>
            <span class="detalle-precio">{{ servicio.precio }}€</span>
          </div>
        </div>

        <button @click="solicitarReserva(servicio)" class="btn-reservar">
          Reservar Cita
        </button>
      </div>
    </div>
  </main>
</template>

<script setup>
// 1. Declaramos que este componente RECIBE la lista de servicios del padre
defineProps({
  listaServicios: {
    type: Array,
    required: true
  }
})

// 2. Declaramos el EVENTO que le vamos a enviar al padre
const emit = defineEmits(['seleccionar-servicio'])

// 3. Función que lanza el grito con los datos del masaje elegido
const solicitarReserva = (servicio) => {
  emit('seleccionar-servicio', servicio)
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
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 30px;
  margin-top: 40px;
}

.tarjeta-servicio {
  background-color: rgba(255, 255, 255, 0.03);
  border-radius: 4px;
  border: 1px solid rgba(255, 223, 175, 0.1);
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
  margin: 12px 0 24px 0;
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