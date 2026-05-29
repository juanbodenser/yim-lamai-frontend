<template>
  <section class="filosofia-seccion">
    <div class="filosofia-contenido">
      <span class="seccion-sub">Nuestra Esencia</span>
      <h2 class="seccion-titulo">El Arte del Bienestar Tailandés</h2>
      <div class="seccion-divisor"></div>
      
      <p class="filosofia-texto">
        En <strong>Yim Lamai</strong> honramos la tradición milenaria del masaje tailandés, concebido no solo como un momento de relajación, sino como una práctica terapéutica para liberar el flujo de energía vital. Nuestro espacio en Madrid está diseñado para desconectar del ruido exterior y reconectar con tu paz interior.
      </p>
    </div>

    <div class="pilares-container">
      <div class="pilar-tarjeta">
        <div class="pilar-icono">✨</div>
        <h3>Terapeutas Certificadas</h3>
        <p>Especialistas formadas en las escuelas más prestigiosas de Tailandia, adaptando cada presión a tus necesidades.</p>
      </div>

      <div class="pilar-tarjeta">
        <div class="pilar-icono">🌿</div>
        <h3>Aceites 100% Orgánicos</h3>
        <p>Utilizamos bálsamos y aceites esenciales naturales, importados y seleccionados por sus propiedades curativas.</p>
      </div>

      <div class="pilar-tarjeta">
        <div class="pilar-icono">🏮</div>
        <h3>Ambiente Sagrado</h3>
        <p>Un entorno cuidado al detalle con iluminación tenue, aromas florales y acústica zen para un aislamiento total.</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.filosofia-seccion {
  background-color: var(--color-fondo-oscuro);
  width: 100%;
  max-width: 1000px;
  margin: 0 auto;
  padding: 80px 20px;
  text-align: center;
}

.filosofia-contenido {
  max-width: 750px;
  margin: 0 auto 60px auto;
}

.seccion-sub {
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--color-dorado-top); /* Tu oro claro */
  font-weight: 500;
}

.seccion-titulo {
  font-size: 2.2rem;
  margin: 10px 0 0 0;
  font-weight: 400;
  letter-spacing: 2px;
  text-transform: uppercase;
  /* Tu degradado premium */
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.seccion-divisor {
  width: 60px;
  height: 1px;
  background-color: var(--color-dorado-bottom);
  margin: 25px auto;
  opacity: 0.6;
}

.filosofia-texto {
  font-size: 1.1rem;
  line-height: 1.8;
  color: var(--color-crema); /* Texto crema suave */
  opacity: 0.9;
  font-weight: 300;
}

/* Contenedor de las 3 tarjetas */
.pilares-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 30px;
  margin-top: 40px;
}

.pilar-tarjeta {
  /* Fondo traslúcido para dar profundidad sobre la madera oscura */
  background-color: rgba(255, 255, 255, 0.02);
  border: 1px solid rgba(255, 223, 175, 0.08); /* Hilo de oro sutil */
  border-radius: 4px; /* Estilo premium recto */
  padding: 40px 25px;
  transition: all 0.3s ease;
}

.pilar-tarjeta:hover {
  transform: translateY(-5px);
  border-color: var(--color-dorado-bottom);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
}

.pilar-icono {
  font-size: 2.2rem;
  margin-bottom: 20px;
  filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
}

.pilar-tarjeta h3 {
  color: var(--color-dorado-top);
  font-size: 1.25rem;
  margin: 0 0 14px 0;
  font-weight: 400;
  letter-spacing: 1px;
}

.pilar-tarjeta p {
  color: var(--color-crema);
  opacity: 0.8;
  font-size: 0.95rem;
  line-height: 1.6;
  font-weight: 300;
}
</style>