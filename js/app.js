/* =================================================================
   EXPEDIENTE CLASIFICADO — lógica
   HTML + CSS + JS puro. Sin dependencias.
   ================================================================= */
(function () {
  'use strict';

  /* =================================================================
     1) CONFIGURACIÓN DE AUDIO
     >>> AQUÍ CAMBIAS LAS RUTAS DE TUS ARCHIVOS <<<

     MÚSICA: se define en index.html con data-music en cada slide.
             Si una slide no lo lleva, sigue sonando la anterior.
             Si cambia, hay fade out + fade in.

     EFECTOS: se registran abajo con un nombre corto, que usas en el
              HTML como data-sfx (al entrar) o data-click-sfx (al pulsar).
     ================================================================= */
  const SFX = {
    retina:    './assets/audio/sfx-retina.mp3',     // escáner de retina (≈9 s)
    documento: './assets/audio/sfx-descifrar-documento.mp3',  // informe de síntesis (11,7 s)
    loading:   './assets/audio/sfx-loading-skills.mp3',       // carga de cada barra de habilidad
    descifrar: './assets/audio/sfx-descifrar.mp3',  // descifrar una foto o un informe
    denied:  './assets/audio/sfx-denegado.mp3',   // "acceso denegado"
    access:  './assets/audio/sfx-acceso.mp3',     // "acceso concedido"
    beep:    './assets/audio/sfx-beep.mp3',       // pitido de consola
    reveal:  './assets/audio/sfx-revelar.mp3',    // desclasificar un bloque
    alert:   './assets/audio/sfx-alerta.mp3',     // alerta de misión
    click:   './assets/audio/sfx-click.mp3',      // clic genérico
    type:    './assets/audio/sfx-tecla.mp3'       // tecleo del terminal
  };
  // No hay efecto de cambio de diapositiva: las transiciones son mudas.

  const CONFIG = {
    // Los mp3 conservan el nombre cuando se sustituyen, así que el
    // navegador seguiría sirviendo el viejo desde su caché. Subiendo
    // este número se fuerza la descarga de los archivos nuevos.
    audioVersion: 3,
    sfxVolume:    0.65,   // volumen de los efectos (0–1)
    musicDb:      -16,    // la música suena 16 dB por debajo de los efectos
    videoDb:      3,      // los vídeos suenan 3 dB por encima de lo normal
    get musicVolume() {   // ese -6 dB convertido a factor de volumen
      return this.sfxVolume * Math.pow(10, this.musicDb / 20);
    },
    fadeDuration: 1600,   // ms del fundido entre canciones
    navSfx:       null,   // efecto al cambiar de slide (null = sin sonido)
    retinaScanMs: 8300,   // duración del escaneo, ajustada al sonido
    typeSpeed:    26,     // ms por carácter en el terminal
    typeSfxEvery: 3,      // suena 'type' cada N caracteres (0 = desactivado)
    // Efectos largos que no deben solaparse consigo mismos: si suenan
    // otra vez, la instancia anterior se corta en vez de acumularse.
    sfxExclusivos: ['documento', 'retina', 'loading'],
    loopMusic:    true
  };

  /* =================================================================
     2) GESTOR DE AUDIO
     ================================================================= */
  const AudioManager = {
    ctx: null,
    unlocked: false,
    muted: false,
    currentSrc: null,
    currentAudio: null,
    sfxCache: Object.create(null),
    _sonando: Object.create(null),   // efectos largos en curso
    _fadeTimers: new WeakMap(),

    /** Se llama dentro del primer gesto real del usuario. */
    unlock() {
      if (this.unlocked) return;
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) {
        try {
          this.ctx = new AC();
          if (this.ctx.state === 'suspended') this.ctx.resume();
        } catch (e) { /* sin Web Audio: seguimos con <audio> normal */ }
      }
      Object.keys(SFX).forEach((name) => this._loadSfx(name));
      this.unlocked = true;
    },

    /** Añade la versión a la ruta, para saltarse la caché del navegador. */
    _url(src) {
      return src + (src.indexOf('?') === -1 ? '?a=' : '&a=') + CONFIG.audioVersion;
    },

    _loadSfx(name) {
      if (this.sfxCache[name]) return this.sfxCache[name];
      const src = SFX[name];
      if (!src) return null;
      const a = new Audio(this._url(src));
      a.preload = 'auto';
      a.volume = CONFIG.sfxVolume;
      this.sfxCache[name] = a;
      return a;
    },

    /** Efecto puntual. Varios pueden solaparse sin cortarse. */
    playSfx(name, volumeScale) {
      if (!name || this.muted || !this.unlocked) return;
      const base = this._loadSfx(name);
      if (!base) return;
      const node = base.cloneNode(true);
      node.volume = Math.max(0, Math.min(1, CONFIG.sfxVolume * (volumeScale || 1)));

      // Los efectos largos se cortan antes de volver a sonar
      if (CONFIG.sfxExclusivos.indexOf(name) !== -1) {
        const previo = this._sonando[name];
        if (previo) { previo.pause(); try { previo.currentTime = 0; } catch (e) {} }
        this._sonando[name] = node;
      }

      const p = node.play();
      if (p && p.catch) p.catch(() => {}); // si falta el mp3, se ignora
    },

    /** Música de fondo con fundido.
        Mientras no se indique otra pista distinta, la actual sigue sonando
        en bucle: una diapositiva con el mismo data-music no la reinicia, y
        si estaba pausada (por cambiar de pestaña) se reanuda donde iba. */
    playMusic(src) {
      if (!src || !this.unlocked) return;

      if (this.currentSrc === src && this.currentAudio) {
        const a = this.currentAudio;
        a.loop = CONFIG.loopMusic;
        if (a.paused && !this.muted) {
          const r = a.play();
          if (r && r.catch) r.catch(() => {});
        }
        return;                       // misma pista: nunca se corta
      }

      const previous = this.currentAudio;
      this.currentSrc = src;

      const next = new Audio(this._url(src));
      next.loop = CONFIG.loopMusic;
      next.volume = 0;
      this.currentAudio = next;

      // Red de seguridad: si algún navegador ignora loop, la relanzamos
      next.addEventListener('ended', () => {
        if (CONFIG.loopMusic && this.currentAudio === next) {
          try { next.currentTime = 0; } catch (e) {}
          const r = next.play();
          if (r && r.catch) r.catch(() => {});
        }
      });

      const p = next.play();
      if (p && p.catch) p.catch(() => {});

      this._fade(next, this.muted ? 0 : CONFIG.musicVolume, CONFIG.fadeDuration);

      if (previous) {
        this._fade(previous, 0, CONFIG.fadeDuration, () => {
          previous.pause();
          previous.src = '';
        });
      }
    },

    _fade(audio, to, duration, onDone) {
      const old = this._fadeTimers.get(audio);
      if (old) cancelAnimationFrame(old);

      const from = audio.volume;
      const start = performance.now();

      const step = (now) => {
        const t = Math.min(1, (now - start) / duration);
        try { audio.volume = Math.max(0, Math.min(1, from + (to - from) * t)); } catch (e) {}
        if (t < 1) {
          this._fadeTimers.set(audio, requestAnimationFrame(step));
        } else {
          this._fadeTimers.delete(audio);
          if (onDone) onDone();
        }
      };
      this._fadeTimers.set(audio, requestAnimationFrame(step));
    },

    /** Amplifica un vídeo por encima de su volumen máximo.
        La propiedad volume no pasa de 1, así que el audio se encamina
        por un nodo de ganancia. Solo se puede enganchar una vez por
        elemento, de ahí la marca. */
    amplificarVideo(v) {
      if (!this.ctx || v._amplificado) return;
      try {
        const fuente = this.ctx.createMediaElementSource(v);
        const ganancia = this.ctx.createGain();
        ganancia.gain.value = Math.pow(10, CONFIG.videoDb / 20);
        fuente.connect(ganancia).connect(this.ctx.destination);
        v._amplificado = true;
      } catch (e) {
        // Si el navegador no deja, el vídeo suena a su volumen normal
      }
      if (this.ctx.state === 'suspended') this.ctx.resume();
    },

    /** Baja la música mientras suena un vídeo, para que se oiga. */
    duckMusic(agachar) {
      if (!this.currentAudio) return;
      const destino = this.muted ? 0
        : (agachar ? CONFIG.musicVolume * 0.25 : CONFIG.musicVolume);
      this._fade(this.currentAudio, destino, 400);
    },

    toggleMute() {
      this.muted = !this.muted;
      if (this.currentAudio) {
        this._fade(this.currentAudio, this.muted ? 0 : CONFIG.musicVolume, 350);
      }
      return this.muted;
    }
  };

  /* =================================================================
     3) EFECTOS DE DIAPOSITIVA
     ================================================================= */

  /** Ráfaga de tecleo: acompaña a cada línea que sale por una terminal.
      La longitud del texto decide cuántos golpes suenan. */
  let typeTimers = [];
  function playTypeBurst(texto) {
    const golpes = Math.min(11, Math.max(3, Math.round((texto || '').length / 4)));
    for (let i = 0; i < golpes; i++) {
      typeTimers.push(setTimeout(() => AudioManager.playSfx('type', 0.5), i * 36));
    }
  }
  function stopTypeBurst() {
    typeTimers.forEach(clearTimeout);
    typeTimers = [];
  }

  /** Escribe el texto de data-type carácter a carácter. */
  function typewriter(el) {
    const text = el.dataset.type || '';
    const delay = parseInt(el.dataset.typeDelay || '0', 10);
    const speed = parseInt(el.dataset.typeSpeed || CONFIG.typeSpeed, 10);
    // En textos largos el tecleo suena más espaciado, o cansa
    const cada = text.length > 120 ? 7 : CONFIG.typeSfxEvery;
    el.textContent = '';
    el.classList.remove('is-typing');

    const run = () => {
      el.classList.add('is-typing');
      let i = 0;
      const tick = () => {
        if (!el.isConnected) return;
        el.textContent = text.slice(0, ++i);
        if (cada && i % cada === 0) AudioManager.playSfx('type', 0.35);
        if (i < text.length) {
          el._typeTimer = setTimeout(tick, speed);
        } else {
          el.classList.remove('is-typing');
        }
      };
      tick();
    };

    clearTimeout(el._typeDelay);
    clearTimeout(el._typeTimer);
    el._typeDelay = setTimeout(run, delay);
  }

  /** Descifrado: el texto arranca como ruido y se va resolviendo.
      Se usa en el informe de síntesis (data-decrypt). */
  const RUIDO = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЫЭЮЯ0123456789#%&@$*/\\<>[]{}=+-';
  function descifrar(el) {
    const texto = el.dataset.decrypt || '';
    const espera = parseInt(el.dataset.decryptDelay || '0', 10);
    const porTick = 2;            // caracteres que se resuelven en cada paso
    const intervalo = 28;         // ms entre pasos

    clearTimeout(el._decDelay);
    clearInterval(el._decTimer);
    el.classList.add('is-cifrado');
    el.textContent = '';

    const azar = () => RUIDO[Math.floor(Math.random() * RUIDO.length)];
    const pinta = (resueltos) => {
      let salida = texto.slice(0, resueltos);
      for (let i = resueltos; i < texto.length; i++) {
        salida += texto[i] === ' ' ? ' ' : azar();
      }
      el.textContent = salida;
    };

    el._decDelay = setTimeout(() => {
      let resueltos = 0;
      let paso = 0;
      pinta(0);
      el._decTimer = setInterval(() => {
        resueltos += porTick;
        paso++;
        pinta(Math.min(resueltos, texto.length));
        if (paso % 9 === 0) AudioManager.playSfx('type', 0.3);
        if (resueltos >= texto.length) {
          clearInterval(el._decTimer);
          el.classList.remove('is-cifrado');
          el.textContent = texto;
        }
      }, intervalo);
    }, espera);
  }

  /** Cuenta de 0 hasta data-count. */
  function countUp(el) {
    const target = parseInt(el.dataset.count || '0', 10);
    const duration = 1200;
    const start = performance.now();
    const step = (now) => {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      el.textContent = String(Math.round(target * eased));
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  /** Cuenta atrás "se autodestruirá en N…" (solo decorativa). */
  function countdown(el) {
    let n = parseInt(el.dataset.from || '10', 10);
    clearInterval(el._cdTimer);
    el.textContent = String(n);
    el._cdTimer = setInterval(() => {
      n -= 1;
      if (n <= 0) {
        el.textContent = '0';
        clearInterval(el._cdTimer);
        return;
      }
      el.textContent = String(n);
      AudioManager.playSfx('beep', 0.3);
    }, 1000);
  }

  /** Muestra el elemento cuando pasan sus data-reveal-after milisegundos. */
  function revealLater(el) {
    const wait = parseInt(el.dataset.revealAfter || '0', 10);
    clearTimeout(el._revealTimer);
    el.classList.add('is-pending');
    el.classList.remove('is-revealed');
    el._revealTimer = setTimeout(() => {
      el.classList.remove('is-pending');
      el.classList.add('is-revealed');
      // data-reveal-sfx: efecto que suena justo al aparecer
      if (el.dataset.revealSfx) AudioManager.playSfx(el.dataset.revealSfx);
      // Si es lo último que faltaba, la diapositiva se puede pasar
      const slide = el.closest('.slide');
      if (slide && el.classList.contains('sintesis__pie')) {
        slide.classList.add('is-unlocked');
      }
    }, wait);
  }

  /** Lanza los efectos propios de la diapositiva que acaba de entrar. */
  function runSlideEffects(slide) {
    slide.querySelectorAll('[data-type]').forEach(typewriter);
    slide.querySelectorAll('[data-count]').forEach(countUp);
    slide.querySelectorAll('.countdown').forEach(countdown);
    // El informe de síntesis trae su propio sonido de descifrado
    if (slide.querySelector('[data-decrypt]')) AudioManager.playSfx('documento');
    slide.querySelectorAll('[data-decrypt]').forEach(descifrar);
    slide.querySelectorAll('[data-reveal-after]').forEach(revealLater);
    if (slide.classList.contains('slide--terminal')) runConsole();
    if (slide.classList.contains('slide--fiesta')) lanzarConfeti();
    else if (slide.classList.contains('slide--sirius')) runSirius();
    else if (slide.classList.contains('slide--moscu')) runMoscu();
    else if (slide.classList.contains('slide--aliado')) runAliado();
    else if (slide.classList.contains('slide--intrusion')) runIntrusion();
    if (slide.classList.contains('slide--letras')) {
      // El mensaje se monta en JS: sin esto la primera visita llega vacía
      if (mensajeHuecos) pintarMensaje(claveResuelta);
      if (letraInput) setTimeout(() => letraInput.focus(), 400);
    } else if (slide.classList.contains('slide--chip') && chipInput) {
      setTimeout(() => chipInput.focus(), 400);
    } else if (slide.classList.contains('slide--codigo') && codigoInput) {
      setTimeout(() => codigoInput.focus(), 400);
    }
  }

  /** Detiene temporizadores al salir de una diapositiva. */
  function stopSlideEffects(slide) {
    slide.querySelectorAll('.countdown').forEach((el) => clearInterval(el._cdTimer));
    slide.querySelectorAll('[data-type]').forEach((el) => {
      clearTimeout(el._typeDelay);
      clearTimeout(el._typeTimer);
    });
    slide.querySelectorAll('[data-decrypt]').forEach((el) => {
      clearTimeout(el._decDelay);
      clearInterval(el._decTimer);
      el.textContent = '';
    });
    slide.querySelectorAll('[data-reveal-after]').forEach((el) => {
      clearTimeout(el._revealTimer);
      el.classList.add('is-pending');
      el.classList.remove('is-revealed');
    });
    if (slide.classList.contains('slide--terminal')) resetConsole();
    if (slide.classList.contains('slide--letras')) resetLetras();
    else if (slide.classList.contains('slide--chip')) resetChip();
    else if (slide.classList.contains('slide--codigo')) resetCodigo();
    if (slide.classList.contains('slide--fiesta')) pararConfeti();
    else if (slide.classList.contains('slide--sirius')) resetSirius();
    else if (slide.classList.contains('slide--moscu')) resetMoscu();
    else if (slide.classList.contains('slide--aliado')) resetAliado();
    else if (slide.classList.contains('slide--intrusion')) resetIntrusion();
    // El perfil táctico vuelve a empezar de cero
    slide.querySelectorAll('.skills--paso .skill').forEach((s) => s.classList.remove('is-visible'));
    const pista = slide.querySelector('.skills__pista');
    if (pista) pista.classList.remove('is-done');
    // Al salir de una ficha, el vídeo se para y vuelve al principio
    slide.querySelectorAll('video').forEach((v) => {
      v.pause();
      try { v.currentTime = 0; } catch (e) {}
    });
    AudioManager.duckMusic(false);   // la música recupera su volumen
  }

  /* =================================================================
     4) NAVEGACIÓN
     ================================================================= */
  const intro       = document.getElementById('intro');
  const deck        = document.getElementById('deck');
  const slides      = Array.from(document.querySelectorAll('.slide'));
  const startBtn    = document.getElementById('startBtn');
  const muteBtn     = document.getElementById('muteBtn');
  const hud         = document.getElementById('hud');
  const slideNum    = document.getElementById('slideNum');
  const slideTotal  = document.getElementById('slideTotal');
  const progress    = document.getElementById('progress');
  const progressBar = document.getElementById('progressBar');
  const frame       = document.getElementById('frame');
  const prevBtn     = document.getElementById('prevBtn');
  const nextBtn     = document.getElementById('nextBtn');
  const restartBtn  = document.getElementById('restartBtn');

  let index = 0;
  let started = false;

  const pad = (n) => String(n).padStart(2, '0');
  slideTotal.textContent = pad(slides.length);

  /** Música que corresponde a una slide (heredando la de las anteriores). */
  function musicFor(i) {
    for (let k = i; k >= 0; k--) {
      if (slides[k].dataset.music) return slides[k].dataset.music;
    }
    return null;
  }

  function goTo(i, opts) {
    const options = opts || {};
    const target = Math.max(0, Math.min(slides.length - 1, i));
    if (target === index && started && !options.force) return;

    stopSlideEffects(slides[index]);

    slides.forEach((s, k) => s.classList.toggle('is-active', k === target));
    index = target;

    /* Una diapositiva con candado vuelve a exigirlo cada vez que se
       entra en ella: si no, al pasar por segunda vez se podría avanzar
       sin hacer lo que pide. */
    if (slides[index].hasAttribute('data-lock')) {
      slides[index].classList.remove('is-unlocked');
    }

    slideNum.textContent = pad(index + 1);
    progressBar.style.width = ((index + 1) / slides.length * 100) + '%';
    refreshNavButtons();

    const music = musicFor(index);
    if (music) AudioManager.playMusic(music);

    const sfx = slides[index].dataset.sfx;
    if (sfx) AudioManager.playSfx(sfx);
    else if (!options.silent && CONFIG.navSfx) AudioManager.playSfx(CONFIG.navSfx);

    runSlideEffects(slides[index]);

    // La URL refleja la diapositiva: al recargar, vuelves a la misma
    if (started && window.history && history.replaceState) {
      history.replaceState(null, '', '#' + (index + 1));
    }
  }

  /** Diapositivas con data-lock no dejan avanzar hasta desbloquearse. */
  function isLocked(slide) {
    return slide.hasAttribute('data-lock') && !slide.classList.contains('is-unlocked');
  }

  /** data-no-prev: el botón ‹ no retrocede (secuencias que se reinician al salir). */
  function blocksPrev(slide) {
    return slide.hasAttribute('data-no-prev');
  }

  function refreshNavButtons() {
    prevBtn.disabled = index === 0 || blocksPrev(slides[index]);
    nextBtn.disabled = index === slides.length - 1;
  }

  function denyAdvance(slide) {
    AudioManager.playSfx('denied', 0.5);
    slide.classList.remove('is-blocked');
    void slide.offsetWidth;            // reinicia la animación
    slide.classList.add('is-blocked');
    setTimeout(() => slide.classList.remove('is-blocked'), 500);
  }

  /* ---------------- Salto directo a una diapositiva ----------------
     Pensado para montar y ensayar: se salta la portada, la conexión y
     los bloqueos. Por URL (…/#5), con las teclas 1 a 9 o desde la
     consola con Presentacion.irA(5). */
  function irA(numero) {
    const idx = Math.max(0, Math.min(slides.length - 1, Number(numero) - 1));
    if (Number.isNaN(idx)) return;

    if (!started) {
      started = true;
      intro.classList.add('is-hidden');
      intro.style.display = 'none';
      deck.hidden = false;
      [muteBtn, hud, progress, frame, prevBtn, nextBtn].forEach((el) => { el.hidden = false; });
    }
    /* Saltar no da por superadas las interacciones: la diapositiva a
       la que se llega sigue pidiendo lo suyo para poder continuar.
       Para esquivarla, se salta otra vez con el número siguiente. */
    goTo(idx, { force: true, silent: true });
  }

  /** Lee el número de diapositiva de la URL (#5). */
  function slideDeLaUrl() {
    const m = (location.hash || '').match(/^#(\d+)$/);
    return m ? Number(m[1]) : null;
  }

  /* --------- Perfil táctico: una capacidad por cada pulsación ---------
     Mientras queden habilidades por mostrar, avanzar las revela en vez
     de pasar de diapositiva. */
  function revelarCapacidad(slide) {
    const lista = slide.querySelector('.skills--paso');
    if (!lista) return false;
    const siguiente = lista.querySelector('.skill:not(.is-visible)');
    if (siguiente) {
      siguiente.classList.add('is-visible');
      AudioManager.playSfx('loading');
      return true;                       // quedaba al menos una
    }
    const pista = slide.querySelector('.skills__pista');
    if (pista && !pista.classList.contains('is-done')) {
      pista.classList.add('is-done');
      const nota = slide.querySelector('.note');
      if (nota) { nota.classList.remove('is-pending'); nota.classList.add('is-revealed'); }
      return true;                       // un paso más para la coletilla
    }
    return false;                        // ya está todo: se puede avanzar
  }

  function next() {
    const current = slides[index];
    if (revelarCapacidad(current)) return;
    if (siguienteRespuestaAliada(current)) return;
    if (isLocked(current)) { denyAdvance(current); return; }
    if (index < slides.length - 1) goTo(index + 1);
  }
  function prev() {
    const current = slides[index];
    if (blocksPrev(current)) { denyAdvance(current); return; }
    if (index > 0) goTo(index - 1);
  }

  /* ============ Secuencia de conexión fallida de la portada ============
     Cada paso: texto, cuándo aparece (ms) y cómo termina.
     Edita libremente los textos y los tiempos. */
  const BOOT_STEPS = [
    { at: 0,    text: '> Localizando servidor central ACC-01…' },
    { at: 900,  text: '> Enlace establecido',            tag: 'ok',   tagText: 'OK' },
    { at: 1800, text: '> Negociando canal cifrado…',     tag: 'ok',   tagText: 'OK' },
    { at: 2700, text: '> Solicitando token de sesión…',  tag: 'warn', tagText: 'SIN RESPUESTA' },
    { at: 3700, text: '> Reintento 2 de 3…',             tag: 'warn', tagText: 'SIN RESPUESTA' },
    { at: 4700, text: 'ENLACE RECHAZADO', fail: true }
  ];
  const BOOT_TOTAL = 5600;   // cuándo salta a la diapositiva de acceso denegado

  const bootSeq = document.getElementById('bootSeq');
  const bootLog = document.getElementById('bootLog');
  const bootBar = document.getElementById('bootBar');
  const bootTimers = [];

  function runBootSequence(onDone) {
    bootLog.innerHTML = '';
    bootBar.style.width = '0%';
    bootBar.classList.remove('is-fail');
    bootSeq.hidden = false;

    BOOT_STEPS.forEach((step) => {
      bootTimers.push(setTimeout(() => {
        const line = document.createElement('p');
        line.className = 'bootseq__line' + (step.fail ? ' is-fail' : '');
        line.textContent = step.text;
        if (step.tagText) {
          const tag = document.createElement('span');
          tag.className = step.tag || 'ok';
          tag.textContent = ' ' + step.tagText;
          line.appendChild(tag);
        }
        bootLog.appendChild(line);
        bootBar.style.width = Math.min(96, (step.at / BOOT_TOTAL) * 100) + '%';
        if (step.fail) {
          AudioManager.playSfx('denied', 0.6);
          bootBar.classList.add('is-fail');
        } else {
          playTypeBurst(step.text);     // los datos salen tecleados
        }
      }, step.at));
    });

    bootTimers.push(setTimeout(onDone, BOOT_TOTAL));
  }

  /* ============ Terminal de conexión remota (diapositiva 06) ============
     Edita libremente los pasos, los tiempos y la pregunta. Cualquier
     respuesta se da por buena: lo único que importa es que escriba algo. */
  const CONSOLE_STEPS = [
    { at: 0,    text: '> ssh allstar7@archivo-central.acc' },
    { at: 700,  text: '> Clave pública aceptada',                    tag: 'ok',   tagText: 'OK' },
    { at: 1500, text: '> Túnel VPN · 3 saltos (Madrid · Reikiavik · ???)' },
    { at: 2400, text: '> Montando unidad remota…' },
    { at: 3200, text: '> Integridad del volumen ……… 100%',           tag: 'ok',   tagText: 'ÍNTEGRO' },
    { at: 4100, text: '> Directorios recuperados: 3' },
    { at: 5000, text: '> Se requiere verificación humana.',          tag: 'warn', tagText: 'PENDIENTE' }
  ];
  const CONSOLE_QUESTION = '¿Qué le regalarías a la agente ALLSTAR7 si no existiera el dinero?';
  const CONSOLE_ANSWER_STEPS = [
    { at: 600,  text: '> Contrastando con el perfil psicológico…' },
    { at: 1600, text: '> Coincidencia suficiente.',  tag: 'ok', tagText: 'VÁLIDA' },
    { at: 2500, text: 'Acceso al archivo concedido', ok: true }
  ];
  const CONSOLE_QUESTION_AT = 6000;   // cuándo aparece la pregunta
  const CONSOLE_ADVANCE_IN  = 1600;   // espera tras el visto bueno

  const consoleBody  = document.getElementById('consoleBody');
  const consoleForm  = document.getElementById('consoleForm');
  const consoleInput = document.getElementById('consoleInput');
  const consoleState = document.getElementById('consoleState');
  let consoleTimers = [];
  let consoleDone = false;

  function consolePrint(text, opts) {
    const o = opts || {};
    const line = document.createElement('p');
    line.className = 'console__line'
      + (o.question ? ' is-question' : '')
      + (o.echo ? ' is-echo' : '')
      + (o.ok ? ' is-ok' : '');
    line.textContent = text;
    if (o.tagText) {
      const tag = document.createElement('span');
      tag.className = o.tag || 'ok';
      tag.textContent = ' ' + o.tagText;
      line.appendChild(tag);
    }
    consoleBody.appendChild(line);
    consoleBody.scrollTop = consoleBody.scrollHeight;
    return line;
  }

  function resetConsole() {
    consoleTimers.forEach(clearTimeout);
    consoleTimers = [];
    stopTypeBurst();
    consoleDone = false;
    if (!consoleBody) return;
    consoleBody.innerHTML = '';
    consoleForm.hidden = true;
    consoleInput.value = '';
    consoleInput.disabled = false;
    consoleState.textContent = 'CONECTANDO';
    consoleState.classList.remove('is-ok');
  }

  function runConsole() {
    resetConsole();
    CONSOLE_STEPS.forEach((step) => {
      consoleTimers.push(setTimeout(() => {
        consolePrint(step.text, step);
        playTypeBurst(step.text);        // los datos salen tecleados
      }, step.at));
    });

    consoleTimers.push(setTimeout(() => {
      consolePrint(CONSOLE_QUESTION, { question: true });
      consoleState.textContent = 'ESPERANDO RESPUESTA';
      consoleForm.hidden = false;
      consoleInput.focus();
      playTypeBurst(CONSOLE_QUESTION);
      typeTimers.push(setTimeout(() => AudioManager.playSfx('alert', 0.4), 520));
    }, CONSOLE_QUESTION_AT));
  }

  if (consoleForm) {
    consoleForm.addEventListener('submit', (e) => {
      e.preventDefault();
      if (consoleDone) return;
      const answer = consoleInput.value.trim();
      if (!answer) { consoleInput.focus(); return; }   // que escriba algo
      consoleDone = true;

      consolePrint('> ' + answer, { echo: true });
      consoleInput.disabled = true;
      consoleForm.hidden = true;
      AudioManager.playSfx('click');

      CONSOLE_ANSWER_STEPS.forEach((step) => {
        consoleTimers.push(setTimeout(() => {
          consolePrint(step.text, step);
          if (step.ok) AudioManager.playSfx('access', 0.7);
          else playTypeBurst(step.text);
          if (step.ok) {
            consoleState.textContent = 'CONECTADO';
            consoleState.classList.add('is-ok');
          }
        }, step.at));
      });

      const last = CONSOLE_ANSWER_STEPS[CONSOLE_ANSWER_STEPS.length - 1].at;
      consoleTimers.push(setTimeout(() => {
        const slide = consoleForm.closest('.slide');
        if (slide) slide.classList.add('is-unlocked');
        next();
      }, last + CONSOLE_ADVANCE_IN));
    });
  }

  /* ============ Código del directorio Experimento futuro ============
     El primer intento falla siempre; después aparece la pista y el
     segundo se da por bueno, escriba lo que escriba. */
  const CODIGO_ERROR = 'Código incorrecto · acceso denegado';
  const CODIGO_PISTA = '[CANAL NO IDENTIFICADO · alias SIRIUS WHITE] «He logrado hackear '
                     + 'el sistema. El código está escondido en el futbolín.»';
  const CODIGO_SIRIUS = '[CANAL NO IDENTIFICADO · alias SIRIUS WHITE] «¡Me están '
                      + 'cifrando los mensajes! Escuchad: no es un código, es una дата. '
                      + 'Tiene que ver con la Navidad, fantasma, pasado, presente y '
                      + 'будущее… Ordenad los числа como un año y buscad donde viven '
                      + 'las historias…, мне обрывают связь»';
  const CODIGO_OK    = 'Código verificado · directorio desbloqueado';

  const keypad       = document.getElementById('keypad');
  const codigoForm   = document.getElementById('codigoForm');
  const codigoInput  = document.getElementById('codigoInput');
  const codigoLog    = document.getElementById('codigoLog');
  const codigoEstado = document.getElementById('codigoEstado');
  let codigoIntentos = 0;
  let codigoTimers = [];

  function codigoPrint(texto, clase) {
    const p = document.createElement('p');
    p.className = 'keypad__linea' + (clase ? ' ' + clase : '');
    p.textContent = texto;
    codigoLog.appendChild(p);
    codigoLog.scrollTop = codigoLog.scrollHeight;
  }

  function resetCodigo() {
    codigoTimers.forEach(clearTimeout);
    codigoTimers = [];
    codigoIntentos = 0;
    if (!keypad) return;
    codigoLog.innerHTML = '';
    codigoInput.value = '';
    codigoInput.type = 'text';            // el primer intento se ve
    codigoInput.placeholder = '· · · ·';
    codigoInput.disabled = false;
    codigoForm.hidden = false;
    codigoEstado.textContent = 'BLOQUEADO';
    codigoEstado.classList.remove('is-ok');
    keypad.classList.remove('is-error', 'is-ok');
  }

  if (codigoForm) {
    codigoForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const codigo = codigoInput.value.trim();
      // El primer intento necesita algo escrito; los siguientes valen vacíos
      if (!codigo && codigoIntentos === 0) { codigoInput.focus(); return; }

      codigoIntentos++;
      // El primero se ve tal cual; a partir del segundo va oculto
      const eco = codigoIntentos === 1 ? codigo : '*'.repeat(codigo.length);
      codigoPrint('> ' + (eco || '—'), 'is-echo');
      codigoInput.value = '';

      if (codigoIntentos === 1) {
        // Siempre falla
        keypad.classList.add('is-error');
        AudioManager.playSfx('denied', 0.6);
        codigoTimers.push(setTimeout(() => {
          codigoPrint(CODIGO_ERROR, 'is-error');
        }, 500));
        codigoTimers.push(setTimeout(() => {
          keypad.classList.remove('is-error');
          codigoPrint(CODIGO_PISTA, 'is-pista');
          AudioManager.playSfx('alert', 0.45);
          // El segundo código se teclea oculto, en asteriscos
          codigoInput.type = 'password';
          codigoInput.placeholder = '• • • •';
          codigoInput.focus();
        }, 1900));
        return;
      }

      if (codigoIntentos === 2) {
        /* El canal vuelve a abrirse: Sirius White suelta la pista buena
           antes de que le corten. Después queda otro intento, el bueno. */
        keypad.classList.add('is-error');
        AudioManager.playSfx('denied', 0.5);
        codigoTimers.push(setTimeout(() => {
          keypad.classList.remove('is-error');
          codigoPrint(CODIGO_SIRIUS, 'is-pista');
          AudioManager.playSfx('alert', 0.45);
          codigoInput.focus();
        }, 800));
        return;
      }

      // A partir del tercer intento, vale cualquier cosa
      codigoInput.disabled = true;
      codigoTimers.push(setTimeout(() => {
        keypad.classList.add('is-ok');
        codigoEstado.textContent = 'DESBLOQUEADO';
        codigoEstado.classList.add('is-ok');
        codigoPrint(CODIGO_OK, 'is-ok');
        codigoForm.hidden = true;
        AudioManager.playSfx('access', 0.75);
      }, 700));
      codigoTimers.push(setTimeout(() => {
        const slide = codigoForm.closest('.slide');
        if (slide) slide.classList.add('is-unlocked');
        next();
      }, 2600));
    });
  }

  /* ============ Intrusión detectada (última diapositiva) ============
     El servidor descubre la sesión y empieza a expulsarnos. La cuenta
     atrás se queda trabada a propósito: aquí se corta por ahora. */
  const INTRUSION_PASOS = [
    { at: 0,    text: '> Auditoría de sesión iniciada por el servidor remoto' },
    { at: 900,  text: '> Huella de conexión rastreada hasta el origen', tag: 'warn', tagText: 'EXPUESTA' },
    { at: 2000, text: '> Credenciales ALLSTAR7 revocadas',              tag: 'warn', tagText: 'SIN ACCESO' },
    { at: 3200, text: '> Contramedidas desplegadas desde el lado español' },
    { at: 4400, text: '> Volcado de nuestra actividad en curso…' },
    { at: 5600, text: 'Se ha avisado al Servicio Federal de Seguridad ruso.', alerta: true }
  ];
  const CUENTA_DESDE = 5;

  const intrusionLog    = document.getElementById('intrusionLog');
  const intrusionEstado = document.getElementById('intrusionEstado');
  const cuentaNum       = document.getElementById('cuentaNum');
  let intrusionTimers = [];

  function resetIntrusion() {
    intrusionTimers.forEach((t) => { clearTimeout(t); clearInterval(t); });
    intrusionTimers = [];
    if (!intrusionLog) return;
    intrusionLog.innerHTML = '';
    intrusionEstado.textContent = 'COMPROMETIDA';
    cuentaNum.textContent = String(CUENTA_DESDE).padStart(2, '0');
    cuentaNum.classList.remove('is-trabado');
  }

  function runIntrusion() {
    resetIntrusion();
    INTRUSION_PASOS.forEach((paso) => {
      intrusionTimers.push(setTimeout(() => {
        const linea = document.createElement('p');
        linea.className = 'console__line' + (paso.alerta ? ' is-alerta' : '');
        linea.textContent = paso.text;
        if (paso.tagText) {
          const tag = document.createElement('span');
          tag.className = paso.tag || 'warn';
          tag.textContent = ' ' + paso.tagText;
          linea.appendChild(tag);
        }
        intrusionLog.appendChild(linea);
        intrusionLog.scrollTop = intrusionLog.scrollHeight;
        if (paso.alerta) AudioManager.playSfx('denied', 0.6);
        else playTypeBurst(paso.text);
      }, paso.at));
    });

    // La cuenta atrás arranca con la aparición del bloque y se traba al final
    intrusionTimers.push(setTimeout(() => {
      let n = CUENTA_DESDE;
      const tic = setInterval(() => {
        n--;
        if (n <= 1) {
          cuentaNum.textContent = '01';
          cuentaNum.classList.add('is-trabado');
          intrusionEstado.textContent = 'RESISTIENDO';
          clearInterval(tic);
          // La cuenta se queda ahí y a partir de aquí ya se puede avanzar
          const slide = cuentaNum.closest('.slide');
          if (slide) slide.classList.add('is-unlocked');
          return;
        }
        cuentaNum.textContent = String(n).padStart(2, '0');
        AudioManager.playSfx('alert', 0.4);
      }, 1600);
      intrusionTimers.push(tic);
    }, 7600));
  }

  /* ============ El agente aliado sostiene la conexión ============
     Nos han mantenido dentro desde el otro lado y piden una clave para
     seguir. Cualquier clave sirve. */
  const ALIADO_PASOS = [
    { at: 0,    text: '> Expulsión interrumpida por un tercero' },
    { at: 1100, text: '> Origen de la interferencia: dentro del propio servidor' },
    { at: 2400, text: '> Identificación: agente infiltrado, alias SIRIUS WHITE', tag: 'ok', tagText: 'ALIADO' },
    { at: 3800, text: '«Os he sostenido la conexión. No preguntéis cómo.»', alerta: true },
    { at: 5200, text: '«Escribidme. Rápido.»', alerta: true }
  ];

  /* Respuestas de Sirius White. La primera llega al enviar el mensaje;
     las demás, con cada pulsación. Tras la última se puede avanzar. */
  const ALIADO_RESPUESTAS = [
    '«Están cifrando vuestros mensajes, no puedo leeros. Comunicaos con el '
    + 'móvil interceptado de la Inspectora.»',
    '«Hay muchas interferencias, no la oigo bien. ¡Que grite!»',
    '«Su voz se entrecorta mucho. ¿Puede ayudarla alguien más? Pero que '
    + 'griten de verdad.»',
    '«Los rusos, para utilizar su tecnología de simulación de futuros, '
    + 'implantaron un chip a toda la población. Los agentes llevan el código '
    + 'en el subconsciente. Tenéis que provocar que salga de su mente: hay '
    + 'ciertas palabras que lo activan, o eso parece. Buena suerte.»'
  ];

  const aliadoLog    = document.getElementById('aliadoLog');
  const aliadoEstado = document.getElementById('aliadoEstado');
  const claveForm    = document.getElementById('claveForm');
  const claveInput   = document.getElementById('claveInput');
  let aliadoTimers = [];
  let aliadoDichas = 0;          // respuestas ya mostradas
  let aliadoEnviado = false;

  function aliadoPrint(texto, paso) {
    const p = document.createElement('p');
    p.className = 'console__line' + (paso && paso.alerta ? ' is-alerta' : '')
                + (paso && paso.echo ? ' is-echo' : '');
    p.textContent = texto;
    if (paso && paso.tagText) {
      const tag = document.createElement('span');
      tag.className = paso.tag || 'ok';
      tag.textContent = ' ' + paso.tagText;
      p.appendChild(tag);
    }
    aliadoLog.appendChild(p);
    aliadoLog.scrollTop = aliadoLog.scrollHeight;
  }

  function resetAliado() {
    aliadoTimers.forEach(clearTimeout);
    aliadoTimers = [];
    aliadoDichas = 0;
    aliadoEnviado = false;
    if (!aliadoLog) return;
    aliadoLog.innerHTML = '';
    claveForm.hidden = true;
    claveInput.value = '';
    claveInput.disabled = false;
    aliadoEstado.textContent = 'INTERVENIDO';
    aliadoEstado.classList.remove('is-ok');
  }

  function runAliado() {
    resetAliado();
    ALIADO_PASOS.forEach((paso) => {
      aliadoTimers.push(setTimeout(() => {
        aliadoPrint(paso.text, paso);
        if (paso.alerta) AudioManager.playSfx('alert', 0.35);
        else playTypeBurst(paso.text);
      }, paso.at));
    });
    aliadoTimers.push(setTimeout(() => {
      claveForm.hidden = false;
      claveInput.focus();
    }, 6300));
  }

  /** Muestra la siguiente respuesta. Devuelve false cuando ya no quedan. */
  function siguienteRespuestaAliada(slide) {
    if (!slide.classList.contains('slide--aliado') || !aliadoEnviado) return false;
    if (aliadoDichas >= ALIADO_RESPUESTAS.length) return false;
    aliadoPrint(ALIADO_RESPUESTAS[aliadoDichas], { alerta: true });
    aliadoDichas++;
    AudioManager.playSfx('alert', 0.35);
    if (aliadoDichas >= ALIADO_RESPUESTAS.length) {
      slide.classList.add('is-unlocked');     // a partir de aquí se avanza
      aliadoEstado.textContent = 'ENLACE PERDIDO';
    }
    return true;
  }

  if (claveForm) {
    claveForm.addEventListener('submit', (e) => {
      e.preventDefault();
      if (aliadoEnviado) return;
      const mensaje = claveInput.value.trim();
      if (!mensaje) { claveInput.focus(); return; }
      aliadoEnviado = true;

      aliadoPrint('> ' + mensaje, { echo: true });
      claveInput.value = '';
      claveInput.disabled = true;
      claveForm.hidden = true;
      AudioManager.playSfx('click');

      aliadoTimers.push(setTimeout(() => {
        siguienteRespuestaAliada(claveForm.closest('.slide'));
      }, 900));
    });
  }

  /* ============ El código del subconsciente ============ */
  const CHIP_OK  = 'Código parcialmente desbloqueado · algoritmo incompleto';
  const CHIP_POR = 'El corte de conexión desvió parte de la transmisión. Faltan '
                 + 'caracteres por recuperar.';

  const chipForm   = document.getElementById('chipForm');
  const chipInput  = document.getElementById('chipInput');
  const chipLog    = document.getElementById('chipLog');
  const chipEstado = document.getElementById('chipEstado');
  const keypadChip = document.getElementById('keypadChip');
  let chipTimers = [];
  let chipHecho = false;

  function resetChip() {
    chipTimers.forEach(clearTimeout);
    chipTimers = [];
    chipHecho = false;
    if (!chipLog) return;
    chipLog.innerHTML = '';
    chipInput.value = '';
    chipInput.disabled = false;
    chipForm.hidden = false;
    chipEstado.textContent = 'A LA ESPERA';
    chipEstado.classList.remove('is-ok');
    keypadChip.classList.remove('is-ok');
  }

  if (chipForm) {
    chipForm.addEventListener('submit', (e) => {
      e.preventDefault();
      if (chipHecho) return;
      const codigo = chipInput.value.trim();
      if (!codigo) { chipInput.focus(); return; }
      chipHecho = true;

      const linea = document.createElement('p');
      linea.className = 'keypad__linea is-echo';
      linea.textContent = '> ' + '*'.repeat(codigo.length);   // el código no se enseña
      chipLog.appendChild(linea);
      chipInput.value = '';
      chipInput.disabled = true;

      chipTimers.push(setTimeout(() => {
        const ok = document.createElement('p');
        ok.className = 'keypad__linea is-ok';
        ok.textContent = CHIP_OK;
        chipLog.appendChild(ok);
        const por = document.createElement('p');
        por.className = 'keypad__linea is-pista';
        por.textContent = CHIP_POR;
        chipLog.appendChild(por);
        chipForm.hidden = true;
        keypadChip.classList.add('is-ok');
        chipEstado.textContent = 'PARCIAL';
        chipEstado.classList.add('is-ok');
        AudioManager.playSfx('access', 0.75);
        const slide = chipForm.closest('.slide');
        if (slide) slide.classList.add('is-unlocked');
      }, 800));
    });
  }

  /* ============ Las letras que faltan ============
     Se ocultan todas las apariciones de las letras de CAROL. Cada
     acierto las revela todas de golpe. */
  const LETRAS_MENSAJE = 'FELIZ CUMPLEAÑOS INSPECTORA';
  const LETRAS_OCULTAS = 'CAROL';          // la palabra clave, en orden
  const LETRAS_FINAL   = 'Identidad confirmada';

  const mensajeHuecos  = document.getElementById('mensajeHuecos');
  const mensajeAviso   = document.getElementById('mensajeAviso');
  const letraForm      = document.getElementById('letraForm');
  const letraInput     = document.getElementById('letraInput');
  const letrasProbadas = document.getElementById('letrasProbadas');
  let claveResuelta = false;

  function pintarMensaje(completo) {
    mensajeHuecos.innerHTML = '';
    // Cada palabra en su propio bloque: así ninguna se parte al saltar línea
    LETRAS_MENSAJE.split(' ').forEach((palabra) => {
      const grupo = document.createElement('span');
      grupo.className = 'mensaje__palabra';
      for (const car of palabra) {
        const oculta = LETRAS_OCULTAS.indexOf(car) !== -1;
        const s = document.createElement('span');
        s.className = 'mensaje__car' + (oculta ? ' mensaje__car--oculta' : '')
                    + (oculta && !completo ? ' is-vacio' : '');
        s.textContent = (oculta && !completo) ? '_' : car;
        grupo.appendChild(s);
      }
      mensajeHuecos.appendChild(grupo);
    });
  }

  /** Las letras de la clave, en orden, bajo el mensaje ya completo. */
  function ordenarIdentidad() {
    letrasProbadas.innerHTML = '';
    letrasProbadas.classList.add('is-identidad');
    for (let i = 0; i < LETRAS_OCULTAS.length; i++) {
      const s = document.createElement('span');
      s.className = 'letras__chip is-bien is-final';
      s.style.animationDelay = (i * 140) + 'ms';
      s.textContent = LETRAS_OCULTAS[i];
      letrasProbadas.appendChild(s);
    }
    AudioManager.playSfx('reveal');
  }

  function resetLetras() {
    claveResuelta = false;
    if (!mensajeHuecos) return;
    pintarMensaje(false);
    letrasProbadas.innerHTML = '';
    letrasProbadas.classList.remove('is-identidad');
    letraForm.hidden = false;
    letraInput.value = '';
    letraInput.disabled = false;
    mensajeHuecos.classList.remove('is-completo');
    mensajeAviso.textContent = 'Los caracteres perdidos componen la palabra clave. Introdúcela en orden.';
    mensajeAviso.className = 'mensaje__aviso';
  }

  /** Quita acentos y mayúsculas, para no ser quisquillosos al comparar. */
  function normalizar(texto) {
    return texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase().trim();
  }

  if (letraForm) {
    letraForm.addEventListener('submit', (e) => {
      e.preventDefault();
      if (claveResuelta) return;
      const intento = normalizar(letraInput.value || '');
      if (!intento) { letraInput.focus(); return; }

      if (intento !== LETRAS_OCULTAS) {
        AudioManager.playSfx('denied', 0.5);
        mensajeAviso.textContent = 'Clave incorrecta. Fíjate en qué caracteres faltan.';
        mensajeAviso.className = 'mensaje__aviso is-mal';
        letraInput.value = '';
        letraInput.focus();
        letraInput.classList.remove('is-error');
        void letraInput.offsetWidth;          // reinicia la sacudida
        letraInput.classList.add('is-error');
        return;
      }

      claveResuelta = true;
      letraInput.disabled = true;
      letraForm.hidden = true;
      pintarMensaje(true);                    // el mensaje se completa
      mensajeHuecos.classList.add('is-completo');
      mensajeAviso.textContent = LETRAS_FINAL;
      mensajeAviso.className = 'mensaje__aviso is-final';
      AudioManager.playSfx('access', 0.75);
      setTimeout(ordenarIdentidad, 700);
      const slide = letraForm.closest('.slide');
      if (slide) slide.classList.add('is-unlocked');
    });
  }

  if (mensajeHuecos) pintarMensaje(false);

  /* ============ Conexión con el servidor de Moscú ============ */
  const MOSCU_PASOS = [
    { at: 0,    text: '> Algoritmo de simulación completado' },
    { at: 1000, text: '> Localizando servidor central…' },
    { at: 2200, text: '> Nodo identificado: 55.7558 N, 37.6173 E' },
    { at: 3400, text: '> Ruta trazada · 3.442 km',             tag: 'warn', tagText: 'EN TRÁNSITO' },
    { at: 4800, text: '> Enlace con Moscú establecido',        tag: 'ok',   tagText: 'ACTIVO' }
  ];

  const moscuLog  = document.getElementById('moscuLog');
  const gpsEstado = document.getElementById('gpsEstado');
  let moscuTimers = [];

  function resetMoscu() {
    moscuTimers.forEach(clearTimeout);
    moscuTimers = [];
    if (!moscuLog) return;
    moscuLog.innerHTML = '';
    gpsEstado.textContent = 'RASTREANDO';
    gpsEstado.classList.remove('is-ok');
  }

  function runMoscu() {
    resetMoscu();
    MOSCU_PASOS.forEach((paso) => {
      moscuTimers.push(setTimeout(() => {
        const linea = document.createElement('p');
        linea.className = 'console__line';
        linea.textContent = paso.text;
        if (paso.tagText) {
          const tag = document.createElement('span');
          tag.className = paso.tag || 'ok';
          tag.textContent = ' ' + paso.tagText;
          linea.appendChild(tag);
        }
        moscuLog.appendChild(linea);
        moscuLog.scrollTop = moscuLog.scrollHeight;
        playTypeBurst(paso.text);
      }, paso.at));
    });
    moscuTimers.push(setTimeout(() => {
      gpsEstado.textContent = 'CONECTADO';
      gpsEstado.classList.add('is-ok');
      AudioManager.playSfx('access', 0.6);
      const slide = moscuLog.closest('.slide');
      if (slide) slide.classList.add('is-unlocked');
    }, 5400));
  }

  /* ============ Sirius White · el listado de traidores ============
     Conversación abierta: da igual lo que se escriba, él sigue con lo
     suyo. Cada mensaje enviado trae la siguiente respuesta. */
  const SIRIUS_RESPUESTAS = [
    '«Sigo con el directorio Futuro. Estoy a punto de hackearlo para daros acceso.»',
    '«Tranquilos, estáis haciendo todos un buen trabajo. Mientras tanto he '
    + 'estado investigando: los chips que os pusieron con las vacunas del '
    + 'Covid. Los lleváis todos.»',
    '«He podido leer quién colaboró para sacar el código y quién se '
    + 'resistió. Está todo registrado, agente por agente.»',
    '«Le mando el listado de traidores a la Inspectora. Que lo abra ella.»',
    '«Yo sigo dentro. No me escribáis más por aquí.»'
  ];

  const siriusLog    = document.getElementById('siriusLog');
  const siriusEstado = document.getElementById('siriusEstado');
  const siriusForm   = document.getElementById('siriusForm');
  const siriusInput  = document.getElementById('siriusInput');
  let siriusDichas = 0;
  let siriusTimers = [];

  function siriusPrint(texto, clase) {
    const p = document.createElement('p');
    p.className = 'console__line' + (clase ? ' ' + clase : '');
    p.textContent = texto;
    siriusLog.appendChild(p);
    siriusLog.scrollTop = siriusLog.scrollHeight;
  }

  function resetSirius() {
    siriusTimers.forEach(clearTimeout);
    siriusTimers = [];
    siriusDichas = 0;
    if (!siriusLog) return;
    siriusLog.innerHTML = '';
    siriusForm.hidden = false;
    siriusInput.value = '';
    siriusInput.disabled = false;
    siriusEstado.textContent = 'EN LÍNEA';
    siriusEstado.classList.add('is-ok');
  }

  function runSirius() {
    resetSirius();
    siriusTimers.push(setTimeout(() => {
      siriusPrint('«Soy yo otra vez. ¿Seguís ahí?»', 'is-alerta');
      AudioManager.playSfx('alert', 0.35);
      siriusInput.focus();
    }, 700));
  }

  if (siriusForm) {
    siriusForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const mensaje = siriusInput.value.trim();
      if (!mensaje) { siriusInput.focus(); return; }

      siriusPrint('> ' + mensaje, 'is-echo');
      siriusInput.value = '';
      AudioManager.playSfx('click');

      if (siriusDichas >= SIRIUS_RESPUESTAS.length) {
        // Ya lo ha dicho todo: no responde más
        siriusTimers.push(setTimeout(() => {
          siriusPrint('… sin respuesta.', null);
        }, 800));
        return;
      }

      const respuesta = SIRIUS_RESPUESTAS[siriusDichas];
      siriusDichas++;
      siriusTimers.push(setTimeout(() => {
        siriusPrint(respuesta, 'is-alerta');
        AudioManager.playSfx('alert', 0.3);
        if (siriusDichas >= SIRIUS_RESPUESTAS.length) {
          siriusEstado.textContent = 'DESCONECTADO';
          siriusEstado.classList.remove('is-ok');
          siriusForm.hidden = true;
          const slide = siriusForm.closest('.slide');
          if (slide) slide.classList.add('is-unlocked');
        } else {
          siriusInput.focus();
        }
      }, 900));
    });
  }

  /* ============ Listado de traidores ============
     Cada agente se marca y se desmarca al pulsarlo. */
  const traidoresCuenta = document.getElementById('traidoresCuenta');
  const agentes = Array.from(document.querySelectorAll('.agente'));

  function actualizarCuenta() {
    if (!traidoresCuenta) return;
    const n = agentes.filter((a) => a.classList.contains('is-traidor')).length;
    traidoresCuenta.textContent = n + ' de ' + agentes.length + ' señalados';
  }

  agentes.forEach((agente) => {
    agente.addEventListener('click', () => {
      const marcado = agente.classList.toggle('is-traidor');
      agente.setAttribute('aria-pressed', marcado ? 'true' : 'false');
      AudioManager.playSfx(marcado ? 'denied' : 'reveal', marcado ? 0.45 : 0.5);
      actualizarCuenta();
    });
  });
  actualizarCuenta();

  /* El botón de entrar al directorio Futuro */
  const entrarFuturo = document.getElementById('entrarFuturo');
  if (entrarFuturo) {
    entrarFuturo.addEventListener('click', () => {
      const slide = entrarFuturo.closest('.slide');
      if (slide) slide.classList.add('is-unlocked');
      next();
    });
  }

  /* ============ Confeti del cierre ============ */
  const COLORES_CONFETI = ['#10eec8', '#ffb340', '#ff4d5e', '#6ea8ff', '#f4f4f8'];
  const confeti = document.getElementById('confeti');
  let confetiTimers = [];

  function lanzarConfeti() {
    if (!confeti) return;
    confeti.innerHTML = '';
    const soltar = (cuantos) => {
      for (let i = 0; i < cuantos; i++) {
        const trozo = document.createElement('i');
        trozo.style.left = Math.random() * 100 + '%';
        trozo.style.background = COLORES_CONFETI[i % COLORES_CONFETI.length];
        trozo.style.animationDuration = (2.6 + Math.random() * 2.4) + 's';
        trozo.style.animationDelay = (Math.random() * 0.6) + 's';
        trozo.style.opacity = 0.65 + Math.random() * 0.35;
        if (Math.random() > 0.5) trozo.style.borderRadius = '50%';
        confeti.appendChild(trozo);
        // Se retira solo para no dejar cientos de nodos colgando
        setTimeout(() => trozo.remove(), 6000);
      }
    };
    soltar(70);
    // dos tandas más, para que no se acabe de golpe
    confetiTimers.push(setTimeout(() => soltar(50), 1400));
    confetiTimers.push(setTimeout(() => soltar(40), 3000));
    AudioManager.playSfx('access', 0.8);
  }

  function pararConfeti() {
    confetiTimers.forEach(clearTimeout);
    confetiTimers = [];
    if (confeti) confeti.innerHTML = '';
  }

  /* -------------------- Arranque -------------------- */
  function enterDeck() {
    bootTimers.forEach(clearTimeout);
    intro.classList.add('is-hidden');
    deck.hidden = false;
    [muteBtn, hud, progress, frame, prevBtn, nextBtn].forEach((el) => { el.hidden = false; });

    requestAnimationFrame(() => goTo(0, { force: true, silent: true }));
    setTimeout(() => { intro.style.display = 'none'; }, 900);
  }

  function start() {
    if (started) return;
    started = true;

    AudioManager.unlock();            // debe ocurrir dentro del gesto del usuario
    AudioManager.playSfx('click');
    AudioManager.playMusic(slides[0].dataset.music);   // música ya desde la portada

    startBtn.hidden = true;
    runBootSequence(enterDeck);       // intenta conectar, falla y entra al deck
  }

  startBtn.addEventListener('click', start);

  /* -------------------- Teclado -------------------- */
  document.addEventListener('keydown', (e) => {
    // Mientras se escribe en la terminal, el teclado no navega
    if (e.target && e.target.closest && e.target.closest('input, textarea')) return;
    if (!started) {
      // En la portada también valen la pantalla completa y el silencio
      if (e.key === 'f' || e.key === 'F') { toggleFullscreen(); return; }
      if (e.key === 'm' || e.key === 'M') { setMuteUI(AudioManager.toggleMute()); return; }
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); start(); }
      return;
    }
    if (deck.hidden) return;   // durante la secuencia de conexión no se navega

    // Enter o espacio sobre un bloque protegido lo descifra
    const focused = document.activeElement;
    if (focused && (focused.classList.contains('evidence') || focused.classList.contains('protegido'))
        && (e.key === 'Enter' || e.key === ' ')) {
      e.preventDefault();
      if (!focused.classList.contains('is-open')) {
        focused.classList.add('is-open');
        AudioManager.playSfx('reveal');
      }
      return;
    }
    switch (e.key) {
      case 'ArrowRight':
      case ' ':
      case 'PageDown':
        e.preventDefault(); next(); break;
      case 'ArrowLeft':
      case 'PageUp':
        e.preventDefault();
        break;
      case 'Home': e.preventDefault(); goTo(0); break;
      case 'End':  e.preventDefault(); goTo(slides.length - 1); break;
      case 'm':
      case 'M':    setMuteUI(AudioManager.toggleMute()); break;
      case 'f':
      case 'F':    toggleFullscreen(); break;
      case 'r':
      case 'R':    restart(); break;
      default:
        // Teclas 1 a 9: salto directo a esa diapositiva
        if (/^[1-9]$/.test(e.key)) { e.preventDefault(); irA(e.key); }
    }
  });

  /* ------------- Clic / toque para navegar -------------
     Solo avanza; retroceder únicamente con el botón ‹.
     Los elementos interactivos no navegan.               */
  deck.addEventListener('click', (e) => {
    if (!started) return;
    if (e.target.closest('button, a, input, .redacted, .sintesis, [data-click-sfx]')) return;
    next();
  });

  /* ------------- Elementos que desbloquean y avanzan -------------
     Cualquier elemento con data-unlock (la carpeta 'Presente', por
     ejemplo) desbloquea su diapositiva y pasa a la siguiente. */
  document.addEventListener('click', (e) => {
    const opener = e.target.closest('[data-unlock]');
    if (!opener) return;
    const slide = opener.closest('.slide');
    if (slide) slide.classList.add('is-unlocked');

    /* En el escritorio: el directorio abierto queda marcado y el
       siguiente empieza a descifrarse, como si fuera a caer después. */
    if (opener.classList.contains('folder')) {
      opener.classList.add('is-opened');
      const meta = opener.querySelector('.folder__meta');
      // El nivel es el de la propia carpeta y no cambia nunca
      meta.textContent = 'Nivel ' + (opener.dataset.nivel || '?') + ' · Abierto';
      const siguiente = opener.parentElement.querySelector('.folder--locked:not(.is-thawing)');
      if (siguiente) {
        siguiente.classList.add('is-thawing');
        siguiente.querySelector('.folder__meta').textContent =
          'Nivel ' + (siguiente.dataset.nivel || '?') + ' · Descifrando…';
      }
    }
    next();
  });

  /* ------------- Vídeos: la música se aparta cuando suenan ------------- */
  document.addEventListener('play', (e) => {
    if (e.target.tagName === 'VIDEO') {
      // También al darle a reproducir desde los controles del vídeo
      AudioManager.amplificarVideo(e.target);
      AudioManager.duckMusic(true);
    }
  }, true);
  ['pause', 'ended'].forEach((evento) => {
    document.addEventListener(evento, (e) => {
      if (e.target.tagName === 'VIDEO') AudioManager.duckMusic(false);
    }, true);
  });

  /* ------------- Un clic sobre el informe lo completa -------------
     Si alguien no quiere esperar a que termine de teclearse. */
  const sintesis = document.getElementById('sintesis');
  if (sintesis) {
    sintesis.addEventListener('click', () => {
      sintesis.querySelectorAll('[data-decrypt]').forEach((el) => {
        clearTimeout(el._decDelay);
        clearInterval(el._decTimer);
        el.textContent = el.dataset.decrypt;
        el.classList.remove('is-cifrado');
      });
      sintesis.querySelectorAll('[data-reveal-after]').forEach((el) => {
        clearTimeout(el._revealTimer);
        el.classList.remove('is-pending');
        el.classList.add('is-revealed');
      });
      const slide = sintesis.closest('.slide');
      if (slide) slide.classList.add('is-unlocked');
    });
  }

  /* ------------- Bloques censurados y pruebas adjuntas ------------- */
  document.addEventListener('click', (e) => {
    const block = e.target.closest('.redacted, .evidence, .protegido');
    if (block && !block.classList.contains('is-open')) {
      block.classList.add('is-open');
      // Si lo descifrado es un vídeo, empieza a reproducirse con sonido
      const v = block.querySelector('video');
      if (v) {
        v.muted = false;
        v.volume = 1;
        AudioManager.amplificarVideo(v);
        const p = v.play();
        if (p && p.catch) p.catch(() => {});
      }
    }
    const sfxEl = e.target.closest('[data-click-sfx]');
    if (sfxEl) AudioManager.playSfx(sfxEl.dataset.clickSfx);
  });

  /* -------------------- Gestos táctiles -------------------- */
  let touchX = null, touchY = null;
  deck.addEventListener('touchstart', (e) => {
    touchX = e.changedTouches[0].clientX;
    touchY = e.changedTouches[0].clientY;
  }, { passive: true });

  deck.addEventListener('touchend', (e) => {
    if (touchX === null) return;
    const dx = e.changedTouches[0].clientX - touchX;
    const dy = e.changedTouches[0].clientY - touchY;
    if (dx < -50 && Math.abs(dx) > Math.abs(dy)) next();
    touchX = touchY = null;
  }, { passive: true });

  /* -------------------- Controles -------------------- */
  prevBtn.addEventListener('click', prev);
  nextBtn.addEventListener('click', next);

  /* ---------------- Escáner de retina (diapositiva 2) ----------------
     Corre la animación, desbloquea la diapositiva y pasa a la siguiente. */
  const retinaBtn  = document.getElementById('retinaBtn');
  const retinaScan = document.getElementById('retinaScan');

  if (retinaBtn && retinaScan) {
    const statusEl = retinaScan.querySelector('.retina-scan__status');
    const barEl    = retinaScan.querySelector('.retina-scan__bar span');
    const phases   = [
      'Analizando patrón vascular…',
      'Comparando con base de datos…',
      'Verificando identidad…',
      'COINCIDENCIA ENCONTRADA'
    ];

    retinaBtn.addEventListener('click', () => {
      retinaBtn.disabled = true;
      retinaScan.hidden = false;

      const total = CONFIG.retinaScanMs;
      const start = performance.now();
      let phase = -1;
      let done = false;

      /* Cierra el escáner y avanza. Es idempotente: la lanza lo primero
         que llegue, el rAF o el temporizador de seguridad. */
      const finish = () => {
        if (done) return;
        done = true;
        clearTimeout(safety);
        retinaScan.hidden = true;
        statusEl.classList.remove('is-ok');
        statusEl.textContent = phases[0];
        barEl.style.width = '0%';
        slides[index].classList.add('is-unlocked');  // desbloquea
        next();
      };

      /* requestAnimationFrame se congela si la pestaña pasa a segundo
         plano, así que este temporizador garantiza el desenlace. */
      const safety = setTimeout(finish, total + 1200);

      const tick = (now) => {
        if (done) return;
        const t = Math.min(1, (now - start) / total);
        barEl.style.width = (t * 100) + '%';

        const p = Math.min(phases.length - 1, Math.floor(t * phases.length));
        if (p !== phase) {
          phase = p;
          statusEl.textContent = phases[p];
          // sin pitidos: durante el escaneo suena el propio sfx-retina
          if (p === phases.length - 1) statusEl.classList.add('is-ok');
        }

        if (t < 1) requestAnimationFrame(tick);
        else setTimeout(finish, 650);
      };
      requestAnimationFrame(tick);
    });
  }

  /* Reinicio: vuelve al principio dejándolo todo como estaba (pide otra vez
     el escaneo y tapa los bloques censurados). Se lanza con la tecla R o
     desde la consola con Presentacion.restart(). */
  function restart() {
    slides.forEach((s) => s.classList.remove('is-unlocked'));
    if (retinaBtn) retinaBtn.disabled = false;
    document.querySelectorAll('.redacted.is-open, .evidence.is-open, .protegido.is-open')
      .forEach((b) => b.classList.remove('is-open'));
    // Las carpetas vuelven a su estado y a su texto original
    document.querySelectorAll('.folder').forEach((f) => {
      const meta = f.querySelector('.folder__meta');
      if (meta && meta.dataset.original) meta.textContent = meta.dataset.original;
      if (f.id === 'folderPresente') f.classList.remove('is-opened');
      f.classList.remove('is-thawing');
    });
    goTo(0, { force: true, silent: true });
  }
  if (restartBtn) restartBtn.addEventListener('click', restart);

  function setMuteUI(muted) {
    muteBtn.classList.toggle('is-muted', muted);
    muteBtn.setAttribute('aria-label', muted ? 'Activar audio' : 'Silenciar audio');
  }
  muteBtn.addEventListener('click', () => setMuteUI(AudioManager.toggleMute()));

  function toggleFullscreen() {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(() => {});
    else document.exitFullscreen().catch(() => {});
  }

  document.addEventListener('visibilitychange', () => {
    const a = AudioManager.currentAudio;
    if (!a) return;
    if (document.hidden) a.pause();
    else if (!AudioManager.muted) { const p = a.play(); if (p && p.catch) p.catch(() => {}); }
  });

  /* El navegador no deja sonar nada hasta que el usuario interactúa.
     Normalmente eso pasa al pulsar "Iniciar desencriptado", pero si se
     entra por URL (…/#12) o se recarga, ese botón no llega a pulsarse.
     Así que el primer gesto, sea cual sea, desbloquea el audio. */
  ['pointerdown', 'keydown', 'touchstart'].forEach((evento) => {
    document.addEventListener(evento, function abrir() {
      AudioManager.unlock();
      // Si ya estábamos dentro, arranca la música que toque
      if (started) {
        const m = musicFor(index);
        if (m) AudioManager.playMusic(m);
      }
      ['pointerdown', 'keydown', 'touchstart'].forEach((e2) =>
        document.removeEventListener(e2, abrir, true));
    }, true);
  });

  // Cada carpeta guarda su rótulo inicial para poder restaurarlo
  document.querySelectorAll('.folder__meta').forEach((m) => {
    m.dataset.original = m.textContent;
  });

  /* Si la URL trae número (…/#5), abre directamente esa diapositiva.
     Ojo: al no haber ningún clic previo, el navegador mantiene el audio
     bloqueado hasta que pulses algo. */
  if (slideDeLaUrl()) irA(slideDeLaUrl());

  // Y responde si cambias el número a mano en la barra de direcciones
  window.addEventListener('hashchange', () => {
    const n = slideDeLaUrl();
    if (n && n - 1 !== index) irA(n);
  });

  // Desde la consola: Presentacion.irA(5)
  window.Presentacion = { goTo, irA, next, prev, restart, AudioManager, CONFIG, SFX };
})();
