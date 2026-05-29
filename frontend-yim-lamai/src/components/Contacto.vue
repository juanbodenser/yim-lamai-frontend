<template>
  <footer class="contacto-seccion">
    <div class="contacto-grid">
      
      <div class="contacto-bloque">
        <h3>Horario Zen</h3>
        <div class="divisor-corto"></div>
        <p><strong>Lunes a Viernes:</strong><br>10:00 - 14:00 | 16:00 - 20:30</p>
        <p><strong>Sábados:</strong><br>10:00 - 14:00</p>
        <p><strong>Domingos:</strong><br>Cerrado por descanso</p>
      </div>

      <div class="contacto-bloque">
        <h3>Ubicación</h3>
        <div class="divisor-corto"></div>
        <p>
          <strong>Yim Lamai</strong><br>
          C. de Fernando el Católico, 63<br>
          Local 20 (Chamberí)<br>
          28015 Madrid
        </p>
      </div>

      <div class="contacto-bloque">
        <h3>Contacto</h3>
        <div class="divisor-corto"></div>
        <p><strong>Teléfono / Bizum:</strong><br>+34 614 81 67 15</p>
        <p><strong>Email:</strong><br>yimlamai.thaims@gmail.com</p>
      </div>

    </div>

    <div class="creditos-pie">
      <p>&copy; 2026 Yim Lamai - Todos los derechos reservados.</p>
      <p class="enlace-legal">Política de Privacidad y Cookies</p>
    </div>
  </footer>
</template>

<style scoped>
.contacto-seccion {
  /* Fondo un pelín más denso que la madera base para enmarcar el cierre de la web */
  background-color: #4c2c16; 
  color: var(--color-crema);
  padding: 80px 20px 30px 20px;
  margin-top: 100px;
  border-top: 1px solid rgba(255, 223, 175, 0.1);
}

.contacto-grid {
  max-width: 1000px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 40px;
  text-align: center;
}

.contacto-bloque h3 {
  color: var(--color-dorado-top);
  font-size: 1.3rem;
  font-weight: 400;
  letter-spacing: 2px;
  text-transform: uppercase;
  margin-bottom: 12px;
}

.divisor-corto {
  width: 40px;
  height: 1px;
  background-color: var(--color-dorado-bottom);
  margin: 0 auto 24px auto;
  opacity: 0.6;
}

.contacto-bloque p {
  font-size: 0.95rem;
  line-height: 1.8;
  color: var(--color-crema);
  opacity: 0.9;
  font-weight: 300;
  margin-bottom: 15px;
}

.creditos-pie {
  max-width: 1000px;
  margin: 60px auto 0 auto;
  border-top: 1px solid rgba(255, 223, 175, 0.1);
  padding-top: 25px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  font-size: 0.85rem;
  color: var(--color-texto-suave);
  font-weight: 300;
}

.enlace-legal {
  cursor: pointer;
  transition: color 0.2s ease;
}

.enlace-legal:hover {
  color: var(--color-dorado-top);
}

@media (max-width: 600px) {
  .contacto-seccion { padding-top: 50px; }
  .creditos-pie {
    flex-direction: column;
    gap: 12px;
    text-align: center;
  }
}
</style>