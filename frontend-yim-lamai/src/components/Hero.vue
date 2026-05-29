<template>
  <header class="hero-contenedor">
    <!-- El vídeo real extraído directamente de su servidor -->
    <video class="video-fondo" autoplay loop muted playsinline crossorigin="anonymous" preload="metadata">
      <source src="../assets/video/d9e88eeb73791dcf8efe953d2686178a.mp4" type="video/mp4">
      <!-- <source src="../assets/video/12453909-uhd_2560_1440_30fps.mp4" type="video/mp4"> -->
    </video>
    
    <!-- Filtro protector sutil: atenúa un pelo más usando el color de fondo corporativo -->
    <div class="overlay-filtro"></div>

    <!-- Contenido del Hero -->
    <div class="hero-contenido">
      
      <img src="../assets/logo3.png" alt="Yim Lamai Logo" class="hero-logo-img" />
      
      <h1 class="seo-titulo-oculto">Yim Lamai Thai Massage</h1>
      
      <p class="hero-subtitulo">Auténtico Masaje Tailandés en Chamberí</p>
      
      <div class="divisor-dorado"></div>
      
      <p class="hero-eslogan">Un oasis de madera, calma y bienestar tradicional en el corazón de Madrid.</p>
      
      <button class="btn-reserva-express">Reserva Express</button>
    </div>
  </header>
</template>

<style scoped>
.hero-contenedor {
  position: relative;
  width: 100%;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  overflow: hidden;
  background-color: var(--color-fondo-oscuro);
}

.video-fondo {
  position: absolute;
  top: 50%;
  left: 50%;
  min-width: 100%;
  min-height: 100%;
  width: auto;
  height: auto;
  transform: translate(-50%, -50%);
  object-fit: cover;
  z-index: 1;
}

/* Filtro que abraza el vídeo con un velo del color corporativo oscuro */
.overlay-filtro {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    to bottom,
    /* rgba(99, 58, 31, 0.4), /* Atenúa usando tu #633a1f */
    /* rgba(99, 58, 31, 0.6) */
    rgba(78, 46, 24, 0.4),
    rgba(78, 46, 24, 0.6)
  );
  z-index: 2;
}

.hero-contenido {
  position: relative;
  z-index: 3;
  text-align: center;
  color: var(--color-crema);
  padding: 0 20px;
  max-width: 800px;
}

/* Solución al tamaño del logo: subido de 110px a 240px */
.hero-logo-img {
  width: 100%;
  max-width: 540px; 
  height: auto;
  margin-bottom: 0px;
  filter: drop-shadow(0px 4px 12px rgba(0,0,0,0.6));
  animation: entradaSuave 1.2s ease forwards;
}

/* EL TRUCO DEL SEO: Google lo lee perfectamente, pero no ocupa espacio ni se ve en la web */
.seo-titulo-oculto {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  border: 0;
}

/* El truco del degradado (Gradient) en el texto del título */
/* .hero-titulo {
  font-size: 4rem;
  font-weight: 300;
  letter-spacing: 10px;
  margin: 0; */
  
  /* Inyección de tus dos colores de degradado */
  /* background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  
  filter: drop-shadow(0 2px 8px rgba(0, 0, 0, 0.7));
  animation: entradaSuave 1.4s ease forwards;
} */

.hero-subtitulo {
  font-size: 1.2rem;
  letter-spacing: 3px;
  text-transform: uppercase;
  color: var(--color-crema);
  margin-top: 10px;
  font-weight: 400;
  animation: entradaSuave 1.6s ease forwards;
}

.divisor-dorado {
  width: 80px;
  height: 1px;
  background-color: var(--color-dorado-bottom);
  margin: 25px auto;
  animation: entradaSuave 1.8s ease forwards;
}

.hero-eslogan {
  font-size: 1.15rem;
  font-style: italic;
  color: var(--color-crema); /* Usamos tu texto normal suave */
  opacity: 0.9;
  line-height: 1.7;
  margin-bottom: 40px;
  font-weight: 300;
  animation: entradaSuave 2s ease forwards;
}

.btn-reserva-express {
  background-color: transparent;
  color: var(--color-dorado-top);
  border: 1px solid var(--color-dorado-bottom);
  padding: 15px 40px;
  font-size: 0.95rem;
  letter-spacing: 2px;
  text-transform: uppercase;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 500;
  animation: entradaSuave 2.2s ease forwards;
}

.btn-reserva-express:hover {
  background: linear-gradient(to bottom, var(--color-dorado-top), var(--color-dorado-bottom));
  color: var(--color-fondo-oscuro);
  box-shadow: 0 0 25px rgba(255, 223, 175, 0.25);
  border-color: transparent;
}

@keyframes entradaSuave {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .hero-titulo { font-size: 2.6rem; letter-spacing: 5px; }
  .hero-logo-img { max-width: 180px; }
  .hero-subtitulo { font-size: 1rem; }
}
</style>