<template>
  <section class="significado-seccion">
    <div class="significado-contenido">
      <!-- Un detalle decorativo sutil -->
      <span class="significado-icono">🌸</span>
      
      <h2 class="significado-titulo">¿Qué significa Yim Lamai?</h2>
      
      <blockquote class="significado-texto">
        “Yim Lamai” describe una sonrisa suave, delicada y
        sincera, que transmite calidez, amabilidad y una
        sensación de tranquilidad. Es una sonrisa sutil, no
        exagerada, que refleja una hospitalidad auténtica
        y el encanto sereno de la cultura tailandesa.
      </blockquote>
      
      <div class="divisor-ondulado"></div>
    </div>
  </section>
</template>

<style scoped>
.significado-seccion {
  background-color: var(--color-fondo-oscuro);
  padding: 80px 20px;
  text-align: center;
  display: flex;
  justify-content: center;
}

.significado-contenido {
  max-width: 650px;
  width: 100%;
}

.significado-icono {
  font-size: 1.5rem;
  opacity: 0.7;
  display: inline-block;
  margin-bottom: 15px;
}

.significado-titulo {
  font-size: 1.8rem;
  letter-spacing: 3px;
  text-transform: uppercase;
  /* Aplicamos tu gradiente a este título también */
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 25px;
  font-weight: 400;
}

.significado-texto {
  font-size: 1.2rem;
  line-height: 1.8;
  color: var(--color-crema);
  font-style: italic;
  font-weight: 300;
  margin: 0;
  position: relative;
}

.divisor-ondulado {
  width: 50px;
  height: 2px;
  background-color: var(--color-dorado-bottom);
  margin: 40px auto 0 auto;
  opacity: 0.4;
}

@media (max-width: 768px) {
  .significado-seccion { padding: 50px 20px; }
  .significado-titulo { font-size: 1.4rem; }
  .significado-texto { font-size: 1.05rem; }
}
</style>