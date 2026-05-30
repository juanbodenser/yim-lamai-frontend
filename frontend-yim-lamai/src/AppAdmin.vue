<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

const listaCitas = ref([])
const cargando = ref(true)

// --- LOGIN --- con Claude
const estaAutenticado = ref(sessionStorage.getItem('admin_auth') === 'true')
const passwordIntroducida = ref('')
const errorLogin = ref(false)
const PASSWORD_ADMIN = 'yimlamai2026' // Cambiar por la que quieras

const intentarLogin = () => {
  if (passwordIntroducida.value === PASSWORD_ADMIN) {
    estaAutenticado.value = true
    sessionStorage.setItem('admin_auth', 'true')
    errorLogin.value = false
  } else {
    errorLogin.value = true
    passwordIntroducida.value = ''
  }
}

const cerrarSesion = () => {
  sessionStorage.removeItem('admin_auth')
  estaAutenticado.value = false
}

// --- PESTAÑA ACTIVA ---
const pestañaActiva = ref('citas') // 'citas' o 'clientes'
// --- CLIENTES ---
const listaClientes = ref([])
const cargandoClientes = ref(false)

const cargarClientes = async () => {
  cargandoClientes.value = true
  try {
    const respuesta = await axios.get('http://127.0.0.1:5000/api/admin/clientes')
    listaClientes.value = respuesta.data
  } catch (error) {
    console.error("Error al cargar clientes:", error)
  } finally {
    cargandoClientes.value = false
  }
}

// Filtro de fecha: por defecto vacío para mostrar "Todas", o 'YYYY-MM-DD'
const filtroFecha = ref('')

// Establecer el filtro al día de hoy automáticamente
const ponerFechaDeHoy = () => {
  const hoy = new Date()
  const yyyy = hoy.getFullYear()
  let mm = hoy.getMonth() + 1
  let dd = hoy.getDate()
  if (mm < 10) mm = '0' + mm
  if (dd < 10) dd = '0' + dd
  filtroFecha.value = `${yyyy}-${mm}-${dd}`
}

// NUEVA FUNCIÓN: Permite sumar o restar días usando las flechas
const cambiarDia = (dias) => {
  // Si el filtro está vacío (por ejemplo, si marcaron "Todas"), nos posicionamos en hoy
  if (!filtroFecha.value) {
    ponerFechaDeHoy()
    return
  }

  // Desestructuramos la fecha actual del filtro (ej: "2026-05-30" -> [2026, 5, 30])
  const [anio, mes, dia] = filtroFecha.value.split('-').map(Number)
  
  // Creamos el objeto de fecha (restando 1 al mes por cómo funciona JavaScript)
  const fechaActual = new Date(anio, mes - 1, dia)
  
  // Sumamos o restamos los días que le pasemos por parámetro (+1 o -1)
  fechaActual.setDate(fechaActual.getDate() + dias)
  
  // Volvemos a formatear a 'YYYY-MM-DD' para actualizar el input
  const yyyy = fechaActual.getFullYear()
  let mm = fechaActual.getMonth() + 1
  let dd = fechaActual.getDate()
  if (mm < 10) mm = '0' + mm
  if (dd < 10) dd = '0' + dd
  
  filtroFecha.value = `${yyyy}-${mm}-${dd}`
}

const cargarCitasAdmin = async () => {
  try {
    const respuesta = await axios.get('http://127.0.0.1:5000/api/admin/citas')
    listaCitas.value = respuesta.data
  } catch (error) {
    console.error("Error al cargar la agenda:", error)
  } finally {
    cargando.value = false
  }
}

// PROPIEDAD COMPUTADA: Filtra las citas en tiempo real según la fecha elegida
const citasFiltradas = computed(() => {
  if (!filtroFecha.value) return listaCitas.value
  return listaCitas.value.filter(cita => cita.fecha === filtroFecha.value)
})

// Formateador de fecha rápido para la tabla (ej: "30 May 2026")
const formatearFechaCorta = (fechaStr) => {
  if (!fechaStr) return ''
  const [año, mes, día] = fechaStr.split('-')
  const fechaObj = new Date(año, mes - 1, día)
  return fechaObj.toLocaleDateString('es-ES', { day: 'numeric', month: 'short', year: 'numeric' })
}

onMounted(() => {
  cargarCitasAdmin()
  ponerFechaDeHoy() // Arranca mostrando la agenda del día actual
})
</script>

<template>

  <!-- PANTALLA DE LOGIN -->
  <div v-if="!estaAutenticado" class="login-overlay">
    <div class="login-card">
      <h2 class="login-titulo">Yim Lamai</h2>
      <p class="login-subtitulo">Panel de Gestión</p>
      
      <form @submit.prevent="intentarLogin" class="login-form">
        <label class="form-label">Contraseña</label>
        <input
          v-model="passwordIntroducida"
          type="password"
          class="form-input"
          placeholder="••••••••"
          autofocus
        />
        <p v-if="errorLogin" class="login-error">Contraseña incorrecta</p>
        <button type="submit" class="btn-entrar">Entrar</button>
      </form>
    </div>
  </div>

  <div v-else class="panel-admin-container">
    
    <header class="admin-header">
      <div class="header-titulos">
        <h2>Yim Lamai</h2>
        <span class="badge-admin">Panel de Gestión v1.0</span>
      </div>

      <div class="header-centro">
        <img src="./assets/logo4.png" alt="Yim Lamai" class="header-logo" />
      </div>

      <div style="display: flex; gap: 10px;">
        <a href="/" class="btn-volver-web">Ver Web Pública</a>
        <button @click="cerrarSesion" class="btn-cerrar-sesion">Cerrar sesión</button>
      </div>
    </header>

    <!-- NAVEGACIÓN POR PESTAÑAS -->
    <nav class="nav-pestañas">
      <button 
        @click="pestañaActiva = 'citas'" 
        :class="['btn-pestaña', { activa: pestañaActiva === 'citas' }]"
      >
        📅 Agenda
      </button>
      <button 
        @click="pestañaActiva = 'clientes'; cargarClientes()" 
        :class="['btn-pestaña', { activa: pestañaActiva === 'clientes' }]"
      >
        👤 Clientes
      </button>
    </nav>

    <!-- CONTENIDO SEGÚN PESTAÑA -->
    <div v-if="pestañaActiva === 'clientes'" class="seccion-clientes">
      <div v-if="cargandoClientes" class="loading-box">
        <p>Cargando clientes...</p>
      </div>

      <div v-else-if="listaClientes.length === 0" class="agenda-vacia">
        <p>No hay clientes registrados todavía.</p>
      </div>

      <div v-else class="contenedor-tabla">
        <table class="tabla-citas">
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Teléfono</th>
              <th>Email</th>
              <th class="text-center">Reservas</th>
              <th class="text-center">Contacto</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="cliente in listaClientes" :key="cliente.id" class="fila-cita">
              <td class="cliente-nombre">{{ cliente.nombre }}</td>
              <td class="cliente-contacto">{{ cliente.telefono }}</td>
              <td class="cliente-contacto">{{ cliente.email }}</td>
              <td class="text-center">
                <span class="badge-reservas">{{ cliente.total_reservas }}</span>
              </td>
              <td class="text-center">
                <div class="grupo-acciones">
                  <a :href="'tel:' + cliente.telefono" class="btn-accion btn-telefono">📞 Llamar</a>
                  <a 
                    :href="'https://wa.me/34' + cliente.telefono + '?text=Hola ' + cliente.nombre + ', le contactamos desde Yim Lamai.'"
                    target="_blank" 
                    class="btn-accion btn-whatsapp"
                  >
                    💬 WhatsApp
                  </a>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <section v-if="pestañaActiva === 'citas'" class="barra-filtros">
      <div class="control-fecha">
        <label for="filtro-calendario" class="label-filtro">Ver Agenda del día:</label>
        <div class="input-grupo">
          
          <!-- CONTENEDOR NUEVO: Enuelve las flechas y el input de fecha -->
          <div class="selector-fecha-flechas">
            <button 
              @click="cambiarDia(-1)" 
              class="btn-flecha-nav" 
              title="Día anterior"
            >
              ◀
            </button>
            
            <input 
              type="date" 
              id="filtro-calendario" 
              v-model="filtroFecha" 
              class="input-fecha-admin"
            />
            
            <button 
              @click="cambiarDia(1)" 
              class="btn-flecha-nav" 
              title="Día siguiente"
            >
              ▶
            </button>
          </div>
          
          <button @click="filtroFecha = ''" class="btn-filtro-todos" :class="{ 'activo': !filtroFecha }">
            Ver Histórico Completo
          </button>
        </div>
      </div>
      
      <div class="resumen-citas">
        Citas encontradas: <strong>{{ citasFiltradas.length }}</strong>
      </div>
    </section>

    <main v-if="pestañaActiva === 'citas'" class="admin-main">
      <div v-if="cargando" class="loading-box">
        <div class="spinner"></div>
        <p>Consultando la base de datos de masajes...</p>
      </div>
      
      <div v-else-if="citasFiltradas.length === 0" class="agenda-vacia">
        <p>No hay citas programadas para el filtro seleccionado.</p>
      </div>

      <div v-else class="contenedor-tabla">
        <table class="tabla-citas">
          <thead>
            <tr>
              <th>Hora</th>
              <th>Fecha</th>
              <th>Cliente</th>
              <th>Tratamiento</th>
              <th>Duración</th>
              <th>Precio</th>
              <th class="text-center">Acciones urgentes</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="cita in citasFiltradas" :key="cita.id" class="fila-cita">
              <td class="celda-hora">{{ cita.hora }}h</td>
              
              <td class="celda-fecha">{{ formatearFechaCorta(cita.fecha) }}</td>
              
              <td>
                <div class="cliente-info">
                  <span class="cliente-nombre">{{ cita.cliente.nombre }}</span>
                  <span class="cliente-contacto">{{ cita.cliente.telefono }}</span>
                </div>
              </td>
              
              <td class="celda-servicio">{{ cita.servicio.nombre }}</td>
              
              <td>{{ cita.servicio.duracion }} min</td>
              
              <td class="celda-precio">{{ cita.servicio.precio }}€</td>
              
              <td class="text-center">
                <div class="grupo-acciones">
                  <a :href="'tel:' + cita.cliente.telefono" class="btn-accion btn-telefono" title="Llamar por teléfono">
                    📞 Llamar
                  </a>
                  <a 
                    :href="'https://wa.me/34' + cita.cliente.telefono + '?text=Hola ' + cita.cliente.nombre + ', le contactamos desde Yim Lamai respecto a su reserva del día ' + formatearFechaCorta(cita.fecha) + ' a las ' + cita.hora + 'h.'" 
                    target="_blank" 
                    class="btn-accion btn-whatsapp"
                    title="Enviar WhatsApp"
                  >
                    💬 WhatsApp
                  </a>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<style scoped>
.panel-admin-container {
  background-color: var(--color-fondo-oscuro);
  min-height: 100vh;
  color: var(--color-crema);
  padding: 30px;
  font-family: 'Segoe UI', sans-serif;
  box-sizing: border-box;
}

/* Cabecera */
.admin-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(255, 223, 175, 0.15);
  padding-bottom: 20px;
  margin-bottom: 25px;
}

/* Los tres hijos ocupan el mismo espacio */
.admin-header > * {
  flex: 1;
}

/* El centro se centra dentro de su tercio */
.header-centro {
  display: flex;
  justify-content: center;
}

/* Los botones de la derecha se alinean al extremo derecho */
.admin-header > div:last-child {
  justify-content: flex-end;
}

.header-logo {
  height: 100px;
  width: auto;
  opacity: 0.9;
}

.header-titulos {
  display: flex;
  align-items: center;
  gap: 15px;
}

.header-titulos h2 {
  color: var(--color-dorado-top);
  margin: 0;
  font-size: 2rem;
  font-weight: 400;
  letter-spacing: 1px;
}

.badge-admin {
  background-color: rgba(255, 223, 175, 0.1);
  border: 1px solid rgba(255, 223, 175, 0.2);
  color: var(--color-dorado-bottom);
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-volver-web {
  color: var(--color-crema);
  text-decoration: none;
  font-size: 0.9rem;
  border: 1px solid rgba(255, 255, 255, 0.2);
  padding: 8px 16px;
  border-radius: 4px;
  transition: all 0.2s;
}

.btn-volver-web:hover {
  background-color: rgba(255, 255, 255, 0.05);
  border-color: var(--color-crema);
}

/* Barra de Filtros */
.barra-filtros {
  background-color: var(--color-tarjeta-oscura);
  border: 1px solid rgba(255, 223, 175, 0.1);
  padding: 20px;
  border-radius: 6px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
  margin-bottom: 25px;
}

.label-filtro {
  display: block;
  font-size: 0.8rem;
  color: var(--color-dorado-top);
  text-transform: uppercase;
  margin-bottom: 6px;
  letter-spacing: 0.5px;
}

.input-grupo {
  display: flex;
  gap: 10px;
}

.input-fecha-admin {
  background-color: rgba(0, 0, 0, 0.4);
  border: 1px solid rgba(255, 223, 175, 0.2);
  color: var(--color-crema);
  padding: 8px 12px;
  border-radius: 4px;
  font-size: 0.95rem;
}

.btn-filtro-todos {
  background-color: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: var(--color-crema);
  padding: 8px 15px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-filtro-todos:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.btn-filtro-todos.activo {
  border-color: var(--color-dorado-bottom);
  color: var(--color-dorado-top);
  background-color: rgba(255, 223, 175, 0.05);
}

.resumen-citas {
  font-size: 1.05rem;
}
.resumen-citas strong {
  color: var(--color-dorado-top);
  font-size: 1.2rem;
}

/* Tabla de Citas */
.contenedor-tabla {
  background-color: var(--color-tarjeta-oscura);
  border: 1px solid rgba(255, 223, 175, 0.1);
  border-radius: 6px;
  overflow-x: auto; /* Por si se ve en pantallas pequeñas */
}

.tabla-citas {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.95rem;
}

.tabla-citas th {
  background-color: rgba(0, 0, 0, 0.3);
  color: var(--color-dorado-top);
  padding: 15px;
  font-weight: 500;
  border-bottom: 2px solid rgba(255, 223, 175, 0.15);
  text-transform: uppercase;
  font-size: 0.8rem;
  letter-spacing: 0.5px;
}

.tabla-citas td {
  padding: 15px;
  border-bottom: 1px solid rgba(255, 223, 175, 0.08);
  vertical-align: middle;
}

.fila-cita:hover {
  background-color: rgba(255, 223, 175, 0.02);
}

.celda-hora {
  font-weight: 600;
  color: var(--color-dorado-bottom);
  font-size: 1.05rem;
}

.celda-fecha {
  color: var(--color-crema);
  opacity: 0.8;
}

.cliente-info {
  display: flex;
  flex-direction: column;
}

.cliente-nombre {
  font-weight: 500;
  color: var(--color-crema);
}

.cliente-contacto {
  font-size: 0.8rem;
  opacity: 0.6;
  margin-top: 2px;
}

.celda-servicio {
  font-style: italic;
}

.celda-precio {
  font-weight: bold;
  color: var(--color-dorado-top);
}

/* Acciones */
.grupo-acciones {
  display: flex;
  gap: 8px;
  justify-content: center;
}

.btn-accion {
  text-decoration: none;
  font-size: 0.8rem;
  padding: 6px 12px;
  border-radius: 4px;
  font-weight: 600;
  transition: opacity 0.2s;
}

.btn-accion:hover {
  opacity: 0.9;
}

.btn-telefono {
  background-color: rgba(255, 255, 255, 0.08);
  color: var(--color-crema);
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.btn-whatsapp {
  background-color: #128C7E; /* Verde WhatsApp oficial */
  color: white;
  border: none;
}

/* Estados de Carga y Vacío */
.loading-box, .agenda-vacia {
  text-align: center;
  padding: 50px 20px;
  background-color: var(--color-tarjeta-oscura);
  border: 1px solid rgba(255, 223, 175, 0.1);
  border-radius: 6px;
  color: var(--color-texto-suave);
}

.text-center { text-align: center; }

/* Contenedor para alinear los botones y el input en la misma línea */
.selector-fecha-flechas {
  display: flex;
  align-items: center;
  gap: 4px; /* Pequeña separación entre las flechas y el input */
}

/* Estilo base para los botones de las flechas */
.btn-flecha-nav {
  background-color: var(--color-crema); /* Un gris suave, o cámbialo por el color de tu interfaz */
  border: 1px solid #d1d5db;
  color: #374151;
  padding: 8px 12px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Efecto al pasar el ratón */
.btn-flecha-nav:hover {
  background-color: #e5e7eb;
  border-color: #9ca3af;
}

/* Efecto al hacer click */
.btn-flecha-nav:active {
  background-color: #d1d5db;
}

.login-overlay {
  background-color: var(--color-fondo-oscuro);
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}

.login-card {
  background-color: var(--color-tarjeta-oscura);
  border: 1px solid rgba(255, 223, 175, 0.15);
  padding: 40px;
  border-radius: 6px;
  width: 100%;
  max-width: 360px;
  text-align: center;
  box-shadow: 0 20px 40px rgba(0,0,0,0.5);
}

.login-titulo {
  color: var(--color-dorado-top);
  font-size: 2rem;
  font-weight: 400;
  letter-spacing: 2px;
  margin: 0 0 5px 0;
}

.login-subtitulo {
  color: var(--color-crema);
  opacity: 0.5;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin: 0 0 30px 0;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 12px;
  text-align: left;
}

.login-error {
  color: #e07070;
  font-size: 0.85rem;
  margin: 0;
}

.btn-entrar {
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
  margin-top: 5px;
  transition: opacity 0.2s;
}

.btn-entrar:hover {
  opacity: 0.9;
}

.nav-pestañas {
  display: flex;
  gap: 8px;
  margin-bottom: 25px;
  border-bottom: 1px solid rgba(255, 223, 175, 0.1);
  padding-bottom: 0;
}

.btn-pestaña {
  background: none;
  border: none;
  border-bottom: 2px solid transparent;
  color: var(--color-crema);
  opacity: 0.5;
  padding: 10px 20px;
  cursor: pointer;
  font-size: 0.95rem;
  transition: all 0.2s;
  margin-bottom: -1px;
}

.btn-pestaña:hover {
  opacity: 0.8;
}

.btn-pestaña.activa {
  opacity: 1;
  border-bottom-color: var(--color-dorado-top);
  color: var(--color-dorado-top);
}

.seccion-clientes {
  margin-top: 0;
}

.badge-reservas {
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.9rem;
}

.btn-cerrar-sesion {
  background: none;
  color: var(--color-crema);
  opacity: 0.5;
  border: 1px solid rgba(255, 255, 255, 0.15);
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.btn-cerrar-sesion:hover {
  opacity: 1;
  border-color: #e07070;
  color: #e07070;
}

.admin-logo-img {
  width: 100%;
  max-width: 80px; 
  height: auto;
  margin-bottom: 0px;
  filter: drop-shadow(0px 4px 12px rgba(0,0,0,0.6));
  animation: entradaSuave 1.2s ease forwards;
}
</style>