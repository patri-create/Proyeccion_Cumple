#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Los datos de las fichas del directorio Presente.

Cada entrada es una diapositiva. Para cambiar un texto, edítalo aquí y
vuelve a ejecutar `python3 tools/generar-fichas.py`.

Campos:
    archivo   ruta dentro de assets/img/presente/
    tipo      'foto' o 'video'
    complices quién sale
    ubicacion dónde y cuándo
    informe   el informe del analista
    sello     lo que aparece en la esquina de la captura
    metodo    solo vídeos: cómo se obtuvo el material
"""

FICHAS = [

    # ----------------------------- MARILUZ
    dict(archivo='Mariluz/1-bolera.jpg', tipo='foto',
         complices='Mariluz',
         ubicacion='Bolera municipal · agosto de 2026',
         sello='CÁM 04 · 22:14:06',
         informe='Se detecta un patrón reiterado de desabastecimiento: las bolas del '
                 'número 11 desaparecían de la pista asignada antes de cada tirada. El '
                 'objetivo y sus cómplices resolvieron la incidencia mediante '
                 'sustracción sistemática de material de las pistas colindantes. No '
                 'consta devolución. El establecimiento no presentó denuncia.'),

    dict(archivo='Mariluz/2-futbol.jpg', tipo='foto',
         complices='Mariluz · Toni',
         ubicacion='Plaza de Cibeles, Madrid · celebración de la selección',
         sello='CÁM 11 · 20:02:41',
         informe='Concentración multitudinaria con presencia confirmada del objetivo. '
                 'Nuestros analistas señalan una anomalía: de los tres sujetos, dos '
                 'declaran lealtad al F. C. Barcelona y el objetivo al Real Madrid. '
                 'Convivencia sostenida durante toda la jornada. Se eleva a Moscú la '
                 'pregunta de cómo una célula con semejante fractura interna no ha '
                 'colapsado todavía.'),

    dict(archivo='Mariluz/3-fichaje.mp4', tipo='video',
         complices='Toni · Mariluz',
         ubicacion='Centro de trabajo del objetivo',
         sello='TERMINAL MÓVIL · EXFILTRADO',
         metodo='Acceso remoto al terminal de una cómplice · descarga completa',
         informe='Registro del último fichaje de la cómplice Mariluz. El gesto se repite '
                 'durante años en millones de centros de trabajo del bloque occidental, '
                 'pero este queda documentado por su carácter definitivo. Nuestro '
                 'departamento no ha sabido determinar si se trata de una liberación o '
                 'de una fuga. Se archiva como ambas cosas.'),

    dict(archivo='Mariluz/4-reggaeton.jpg', tipo='foto',
         complices='Mariluz · Toni',
         ubicacion='Festival Los 40 Urban, Alcorcón · septiembre de 2026',
         sello='CÁM 07 · 23:48:12',
         informe='El objetivo accede a un recinto musical durante las fiestas locales. '
                 'La megafonía reproduce material de reguetón anterior a 2012. Se '
                 'observa en ambos sujetos un conocimiento literal de las letras que '
                 'supera con holgura el de cualquiera de nuestros agentes sobre el himno '
                 'nacional. Capacidad de memorización: preocupante.'),

    # ----------------------------- LOLA
    dict(archivo='Lola/1-bingo.jpg', tipo='foto',
         complices='Sara',
         ubicacion='Boda de Lola y Juancar · 16 de mayo de 2026',
         sello='CÁM 02 · 19:33:50',
         informe='Durante el convite se celebra un bingo musical. El objetivo participa '
                 'con una intensidad que no corresponde al premio en juego. Se descarta '
                 'que el cartón contuviera instrucciones cifradas, aunque el analista '
                 'firmante lo comprobó dos veces.'),

    dict(archivo='Lola/2-boda.jpg', tipo='foto',
         complices='Sara · Juancar · Lola',
         ubicacion='Boda de Lola y Juancar · 16 de mayo de 2026',
         sello='CÁM 02 · 20:10:27',
         informe='Documento gráfico de la unión matrimonial de dos miembros del círculo. '
                 'El objetivo asiste en calidad de testigo afectivo. Durante el acto '
                 'nuestros observadores registran un intercambio discreto entre el '
                 'objetivo y una de las cómplices: algo pasó de mano a mano sin que '
                 'nadie alrededor pareciera advertirlo. No ha podido determinarse si se '
                 'trataba de información clasificada, de un pañuelo o de un trozo de '
                 'tarta.'),

    dict(archivo='Lola/3-semana-santa.mp4', tipo='video',
         complices='Civiles sin interés',
         ubicacion='Sandín · Semana Santa, 20 de abril de 2019',
         sello='CÁM EXTERIOR · INTERVENIDA',
         metodo='Intervención de cámara de seguridad de la vía pública',
         informe='Material recuperado de una cámara exterior durante las celebraciones '
                 'de Semana Santa. El objetivo participa en una tradición local cuyo '
                 'significado nuestros analistas no han logrado descifrar pese a siete '
                 'visionados. Se adjunta sin interpretación.'),

    dict(archivo='Lola/4-discoteca.jpg', tipo='foto',
         complices='Juanki',
         ubicacion='Discoteca de Fuenlabrada · 11 de mayo de 2018',
         sello='CÁM 09 · 02:51:38',
         informe='Reunión nocturna en local de ocio. La hora del registro desaconseja '
                 'cualquier conclusión sobre la capacidad operativa de los sujetos. Se '
                 'hace constar que al día siguiente ambas acudieron a sus obligaciones.'),

    dict(archivo='Lola/5-escapada.jpg', tipo='foto',
         complices='Juanki',
         ubicacion='Escapada de fin de semana · mayo de 2018',
         sello='CÁM 01 · 17:22:04',
         informe='ALERTA DE MANIPULACIÓN. El peritaje de la imagen confirma que el cielo '
                 'ha sido sustituido digitalmente. Las condiciones meteorológicas reales '
                 'eran de cobertura total. El cielo insertado procede de una película de '
                 'animación infantil. Si el círculo del objetivo falsifica el tiempo '
                 'atmosférico con esta soltura, debemos asumir que falsifica cualquier '
                 'cosa.'),

    dict(archivo='Lola/6-provenzal.jpg', tipo='foto',
         complices='Juanki',
         ubicacion='El Provenzal · 3 de febrero de 2019',
         sello='CÁM 05 · 21:47:19',
         informe='Encuentro en local de restauración. El objetivo aparece con una '
                 'cerveza en la mano, circunstancia que se repite en un número de '
                 'registros de este expediente que empieza a resultar llamativo. Nuestro '
                 'departamento no descarta una dependencia del alcohol susceptible de '
                 'ser explotada como vía de presión. Se seguirá estudiando.'),

    dict(archivo='Lola/7-vogue.jpg', tipo='foto',
         complices='Juanki',
         ubicacion='Sala Vogue · carnaval, 3 de marzo de 2019',
         sello='CÁM 03 · 01:16:55',
         informe='Los sujetos acuden disfrazados a una celebración de carnaval. El uso '
                 'deliberado de identidades falsas durante una noche entera, a la vista '
                 'de todos y sin que nadie lo considere sospechoso, es exactamente el '
                 'tipo de cobertura que llevamos décadas intentando perfeccionar.'),

    dict(archivo='Lola/8-spiderman.jpg', tipo='foto',
         complices='Juanki (autor del registro) · Pili',
         ubicacion='Vía pública, antes de acceder a la sala · 3 de marzo de 2019',
         sello='CÁM EXTERIOR · LOCAL CONTIGUO',
         informe='Registro captado por la cámara de seguridad de un establecimiento '
                 'contiguo. Previo al acceso al local, y tras un periodo de consumo en '
                 'el interior de un vehículo, el objetivo trepa por una farola. Un '
                 'cómplice documenta la acción afirmando que se trata de Spider-Man. El '
                 'informe no entra a valorar la veracidad de la afirmación, pero deja '
                 'constancia de que la farola aguantó.'),

    # ----------------------------- SARA
    dict(archivo='Sara/1-baloncesto.jpg', tipo='foto',
         complices='Sara',
         ubicacion='Colegio NILE · temporada 2006',
         sello='ARCHIVO HISTÓRICO · 2006',
         informe='Origen documentado del vínculo. Ambas coinciden en un equipo de '
                 'baloncesto pese a no compartir centro escolar. El contacto se '
                 'interrumpe una temporada y se reanuda después sin pérdida de '
                 'intensidad. Veinte años de continuidad operativa. Ninguna de nuestras '
                 'redes ha durado tanto.'),

    dict(archivo='Sara/2-pijama.jpg', tipo='foto',
         complices='Sara',
         ubicacion='Vía pública, primera hora de la mañana',
         sello='CÁM 06 · 08:12:33',
         informe='Tras una noche sin descanso en domicilio de una tercera, los sujetos '
                 'salen a la calle en ropa de dormir y envueltos en mantas con el objeto '
                 'de adquirir churros. Se valoró clasificar la salida como un descuido '
                 'operativo. Se descarta: la elección es deliberada y, a juicio del '
                 'analista, acertada.'),

    dict(archivo='Sara/3-gym.jpg', tipo='foto',
         complices='Sara',
         ubicacion='Gimnasio · vestuario',
         sello='CÁM 08 · 19:05:44',
         informe='Finalizada la etapa de baloncesto, ambas mantienen la actividad física '
                 'en un gimnasio. Se descarta el entrenamiento de resistencia bajo '
                 'sufrimiento, habitual en nuestra escuela, en favor de clases de zumba. '
                 'Rendimiento: alto. Sufrimiento: ninguno. Moscú no entiende el método, '
                 'pero no puede discutir los resultados.'),

    dict(archivo='Sara/4-oporto.jpg', tipo='foto',
         complices='Sara',
         ubicacion='Oporto, Portugal · 2020',
         sello='CÁM 14 · 13:27:09',
         informe='Desplazamiento internacional del objetivo. Se documenta consumo de '
                 'cerveza y vino local y una hostilidad declarada hacia el desnivel '
                 'urbano de la ciudad. El informe de la cómplice sostiene que las '
                 'cuestas tuvieron efectos escultóricos y que el objetivo subió más que '
                 'ella. Pese a los años y a los caminos separados, la cómplice declara '
                 'que siempre vuelve. Se adjunta esa declaración sin tachaduras.'),

    dict(archivo='Sara/5-culo.mp4', tipo='video',
         complices='Sara y otros sujetos de bajo interés',
         ubicacion='Indeterminada',
         sello='TERMINAL MÓVIL · EXFILTRADO',
         metodo='Recuperación de archivo borrado en terminal antiguo',
         informe='Grabación recuperada de un dispositivo obsoleto. En el segundo cuatro '
                 'se aprecia cómo un sujeto no identificado agrede al objetivo en la '
                 'región glútea. La agresión no provoca reacción defensiva alguna, lo '
                 'que apunta o bien a un entrenamiento excepcional o bien a confianza '
                 'previa con el agresor. No se descarta que se trate de un elemento '
                 'terrorista infiltrado en el círculo. Se abre línea de investigación.'),

    dict(archivo='Sara/6-bailar.mp4', tipo='video',
         complices='Sara',
         ubicacion='Local nocturno · material de archivo',
         sello='CÁM INTERIOR · INTERVENIDA',
         metodo='Intervención de cámara interior del local',
         informe='Registro nocturno de baja iluminación. El objetivo ejecuta una '
                 'coreografía no catalogada en ninguno de nuestros manuales. Los '
                 'intentos de reproducirla en la sede de Moscú se saldaron con dos '
                 'lumbalgias.'),

    # ----------------------------- SILVIA
    dict(archivo='Silvia/1-escapada.jpg', tipo='foto',
         complices='Silvia',
         ubicacion='Escapada tras la jornada laboral · 2018',
         sello='CÁM 10 · 18:40:21',
         informe='Una de las numerosas salidas inmediatamente posteriores al turno de '
                 'trabajo en el centro comercial. El patrón se repite con tal '
                 'regularidad que nuestro departamento llegó a interpretarlo como un '
                 'sistema de contactos encubiertos. Era simplemente que no querían irse '
                 'a casa.'),

    dict(archivo='Silvia/2-warner.jpg', tipo='foto',
         complices='Silvia',
         ubicacion='Parque Warner · verano de 2018',
         sello='CÁM 12 · 11:58:03',
         informe='Operación con fallo en la fase de planificación. El objetivo, '
                 'encargado de adquirir las entradas, las compró para un día distinto '
                 'del acordado. Pese al error, la misión se ejecutó. Se anota en el '
                 'expediente como precedente: cuando el objetivo se equivoca, improvisa, '
                 'y suele salirle bien.'),

    dict(archivo='Silvia/3-boda.jpg', tipo='foto',
         complices='Silvia',
         ubicacion='Boda de la cómplice Silvia · septiembre de 2025',
         sello='CÁM 02 · 18:25:14',
         informe='Tras años de vínculo sostenido, el objetivo acude a la boda de la '
                 'cómplice. La asistencia estaba descontada por todas las partes, '
                 'incluida esta agencia. Hay lealtades que no hace falta verificar.'),

    # ----------------------------- TONI
    dict(archivo='Toni/1-carros.jpg', tipo='foto',
         complices='Toni',
         ubicacion='Aparcamiento del centro de trabajo · 28 de septiembre de 2025',
         sello='CÁM 15 · 16:33:47',
         informe='Jornada de baja carga de trabajo. El objetivo se introduce en un carro '
                 'de la compra y un cómplice lo impulsa a lo largo del aparcamiento. Se '
                 'descarta el uso de vehículo no autorizado como técnica de evasión: '
                 'nuestros analistas coinciden en que lo hacían porque estaban '
                 'aburridos.'),

    dict(archivo='Toni/2-pintar.jpg', tipo='foto',
         complices='Toni',
         ubicacion='Local de ocio, antes de la hora acordada · 31 de octubre de 2025',
         sello='CÁM 13 · 22:07:58',
         informe='A la espera de la hora de entrada, un cómplice se queda dormido. El '
                 'objetivo aprovecha el lapso para intervenir su rostro con material de '
                 'maquillaje. Se señala la rapidez de ejecución y la ausencia total de '
                 'remordimiento. Técnica compatible con nuestros manuales de '
                 'aprovechamiento de la vulnerabilidad del adversario.'),

    # ----------------------------- ROBER
    dict(archivo='Rober/1-segovia.jpg', tipo='foto',
         complices='Rober',
         ubicacion='Segovia · sábado de libranza',
         sello='CÁM 16 · 12:44:30',
         informe='Desplazamiento no planificado a Segovia, motivado únicamente por '
                 'coincidir ambos sujetos en día libre. Se documenta inspección visual '
                 'del acueducto, deambulación sin rumbo por el casco antiguo y comida en '
                 'un establecimiento situado justo detrás del monumento. Improvisación '
                 'total y resultado satisfactorio: el método del objetivo, en una frase.'),

    dict(archivo='Rober/2-dormida.jpg', tipo='foto',
         complices='Rober',
         ubicacion='Tren de vuelta · madrugada',
         sello='CÁM 17 · 05:19:12',
         informe='Los sujetos ocultan una botella en un matorral antes de acceder al '
                 'local y la recuperan a la salida. Durante el trayecto de vuelta el '
                 'objetivo se duerme sin soltarla. El cómplice declara que fue imposible '
                 'retirársela ni en ese estado. Se incorpora al expediente como mejor '
                 'ejemplo documentado de custodia de material sensible.'),

    # ----------------------------- SAHILY
    dict(archivo='Sahily/1-macarrones.jpg', tipo='foto',
         complices='Toni · Sahily',
         ubicacion='Casa con piscina · julio de 2024',
         sello='CÁM 18 · 14:52:36',
         informe='Los sujetos consumen macarrones en un inmueble alquilado para unos '
                 'días de verano. La cómplice que aporta el testimonio precisa que no '
                 'volverán nunca a esa casa. El informe no indaga en los motivos. El '
                 'informe respeta ciertos silencios.'),

    dict(archivo='Sahily/2-musculo.mp4', tipo='video',
         complices='Sahily · Mariluz',
         ubicacion='Gimnasio de calle · mayo de 2026',
         sello='TERMINAL MÓVIL · EXFILTRADO',
         metodo='Acceso al terminal de una cómplice · descarga parcial',
         informe='Tras un festival de flamenco y un consumo moderado de cerveza, el '
                 'objetivo decide acreditar su fuerza física en un aparato de gimnasia '
                 'urbana. La demostración confirma el 87 que esta agencia le había '
                 'asignado en fuerza. Se mantiene la puntuación.'),

    dict(archivo='Sahily/3-nodespedida.jpg', tipo='foto',
         complices='Sahily · Toni · Jessica',
         ubicacion='Papa Johns · mayo de 2026',
         sello='CÁM 19 · 21:30:08',
         informe='Cena convocada bajo la denominación expresa de "no despedida". El '
                 'análisis semántico sugiere una negación deliberada del hecho que se '
                 'estaba celebrando. Técnica de negación emocional que nuestros agentes '
                 'reconocen y que, por experiencia, no funciona.'),

    # ----------------------------- JESSICA
    dict(archivo='Jessica/1-scary-night.jpg', tipo='foto',
         complices='Jessica',
         ubicacion='Halloween Scary Night · hace tres años',
         sello='CÁM 20 · 03:02:44',
         informe='Siete horas continuadas de atracciones y pasajes del terror, de 20:00 '
                 'a 03:00. Los sujetos acudieron caracterizados como villanos. Consta '
                 'preocupación sostenida ante la posibilidad de ser elegidos para '
                 'dirigir la fila en el pasaje de Batman, precisamente por ir '
                 'disfrazados de villanos. Nuestros agentes de campo han sufrido crisis '
                 'de identidad menos elaboradas.'),

    dict(archivo='Jessica/2-navidades.jpg', tipo='foto',
         complices='Jessica',
         ubicacion='Centro de trabajo · campaña de Navidad',
         sello='CÁM 21 · 17:44:51',
         informe='Registro obtenido de forma clandestina y a gran velocidad para evitar '
                 'la detección por parte de la superior jerárquica. El sujeto Manu, '
                 'asignado al papel de Papá Noel, posó después en una segunda toma. Se '
                 'destaca la capacidad del objetivo para ejecutar operaciones '
                 'encubiertas en su propio puesto de trabajo.'),

    dict(archivo='Jessica/3-cenando.jpg', tipo='foto',
         complices='Jessica · Sahily · Toni',
         ubicacion='Cumpleaños de Toni, después del turno',
         sello='CÁM 22 · 22:19:05',
         informe='Imagen provocada deliberadamente por dos cómplices con el único fin de '
                 'disponer de más material gráfico que enviar. Esta agencia reconoce la '
                 'maniobra: es exactamente lo que hacemos nosotros, pero con peor '
                 'intención.'),

    dict(archivo='Jessica/4-despedida.jpg', tipo='foto',
         complices='Jessica · Christian',
         ubicacion='Foster y salón recreativo · despedida de Christian',
         sello='CÁM 23 · 23:51:17',
         informe='Cena de despedida tras la aprobación de una oposición por parte del '
                 'sujeto Christian, con traslado a Baeza por un año. El grupo prolongó '
                 'la noche en un salón recreativo acumulando puntos hasta obtener un '
                 'llavero del Capitán América, entregado como recordatorio. Nuestra '
                 'agencia despide a sus agentes con un sobre y un formulario.'),

    # ----------------------------- GURUPASO
    dict(archivo='Gurupaso/1-avion.jpg', tipo='foto',
         complices='Rubén',
         ubicacion='Vuelo a Mánchester, Reino Unido · 2015',
         sello='CÁM 24 · 07:33:26',
         informe='Primer desplazamiento aéreo documentado del objetivo. Se registran '
                 'signos de nerviosismo previos al despegue, mitigados por la presencia '
                 'del cómplice Rubén. Destino: Mánchester, para reunirse con una tercera '
                 'persona desplazada allí. Esa tercera persona es la autora material de '
                 'este expediente.'),

    dict(archivo='Gurupaso/2-merienda.jpg', tipo='foto',
         complices='Patri',
         ubicacion='Centro comercial Loranca · 2010',
         sello='CÁM 25 · 20:58:40',
         informe='Adquisición de merienda a una hora incompatible con el concepto de '
                 'merienda. Los sujetos compraron un surtido de galletas y un pack de '
                 'cuatro bricks de leche al desconocer que podían adquirirse por '
                 'separado. No ha podido determinarse si disponían de cuenco o de '
                 'cucharas. Esta agencia ha dedicado recursos a averiguarlo sin éxito.'),

    dict(archivo='Gurupaso/3-trasnochaso.jpg', tipo='foto',
         complices='Rubén · Patri',
         ubicacion='Domicilio particular · noche completa, 2014',
         sello='CÁM 26 · 04:27:53',
         informe='Vigilia completa con visionado de cine de terror y contacto con '
                 'desconocidos a través de plataformas de vídeo aleatorio. A mitad de la '
                 'noche los sujetos oyeron un estruendo y comprobaron que el edificio '
                 'chorreaba agua sin que estuviera lloviendo. El suceso no fue nunca '
                 'explicado. Esta agencia tampoco ha logrado explicarlo. Es la única '
                 'línea de este expediente que nos preocupa de verdad.'),

    dict(archivo='Gurupaso/4-grajeas.mp4', tipo='video',
         complices='Rubén · Patri',
         ubicacion='Banco de parque público · a plena luz del día',
         sello='CÁM EXTERIOR · INTERVENIDA',
         metodo='Cámara de vigilancia urbana · grabación continua',
         informe='Tres sujetos sentados en un banco público ingieren confitería de '
                 'pequeño formato mientras manipulan un terminal móvil. La reunión se '
                 'celebra a plena luz y sin medidas de contravigilancia de ningún tipo. '
                 'Nuestro departamento ha descartado que sea una tapadera: es '
                 'sencillamente una tarde.'),

    # ----------------------------- FAMILIA
    dict(archivo='Familia/1-abuela.jpg', tipo='foto',
         complices='Matriarca del núcleo familiar',
         ubicacion='Domicilio familiar · celebración de cumpleaños',
         sello='CÁM 27 · 18:15:22',
         informe='El objetivo sostiene una tarta ante una ciudadana de edad muy '
                 'avanzada, identificada como la matriarca del núcleo. Las velas '
                 'numéricas confirman una cifra que nuestros analistas verificaron dos '
                 'veces por incredulidad. Se descarta valor operativo. Se mantiene en el '
                 'expediente porque el analista firmante tiene abuela.'),

    dict(archivo='Familia/2-eko.jpg', tipo='foto',
         complices='Ejemplar canino "Eko"',
         ubicacion='Entorno rural · exterior',
         sello='CÁM 28 · 12:09:17',
         informe='El objetivo transporta en brazos a un ejemplar canino de pelaje '
                 'bicolor. El animal no opone resistencia. Se ha valorado la posibilidad '
                 'de aproximarnos al objetivo a través del perro. Se desestima: el perro '
                 'parece más leal que la mayoría de nuestros informadores.'),

    dict(archivo='Familia/3-familia.jpg', tipo='foto',
         complices='Núcleo familiar al completo (12 sujetos)',
         ubicacion='Congreso de los Diputados, Madrid',
         sello='CÁM 29 · 11:36:48',
         informe='ATENCIÓN. El núcleo familiar del objetivo se fotografía al completo '
                 'ante la sede del poder legislativo español, junto a los leones de '
                 'bronce de la entrada. Doce sujetos. Ninguna medida de discreción. '
                 'Moscú solicitó ampliación urgente del análisis. Conclusión del '
                 'analista: es una foto de familia haciendo turismo. Expediente devuelto '
                 'con esa única línea.'),

    dict(archivo='Familia/3-hermano-padre.jpg', tipo='foto',
         complices='Padre y hermano del objetivo',
         ubicacion='Acto militar oficial',
         sello='CÁM 30 · 13:04:55',
         informe='PRIORIDAD MÁXIMA. El objetivo posa junto a dos familiares directos, '
                 'ambos con uniforme del Ejército de Tierra y condecoraciones visibles, '
                 'en el curso de un acto militar oficial. Tres personas de la misma '
                 'sangre, dos de ellas con mando, reunidas en dependencias militares. '
                 'Nuestros analistas dan por hecho que la conversación posterior a la '
                 'fotografía versó sobre operaciones contra la Federación Rusa y, con '
                 'toda probabilidad, sobre las vías de entrada por el flanco oriental. '
                 'Es el hallazgo más grave de este expediente.'),

    dict(archivo='Familia/4-mundial.jpg', tipo='foto',
         complices='Padre del objetivo',
         ubicacion='Domicilio familiar · retransmisión de la selección',
         sello='CÁM 31 · 21:58:31',
         informe='Ambos sujetos visten la equipación de la selección española y '
                 'despliegan una bandera nacional de gran formato en el interior del '
                 'domicilio. El fervor patriótico documentado es absoluto y no admite '
                 'matices. Nuestro departamento concluye que una familia capaz de '
                 'desplegar su bandera con esta naturalidad en su propio salón aspira, '
                 'antes o después, a desplegarla sobre Moscú. Se recomienda vigilancia '
                 'permanente.'),

    dict(archivo='Familia/5-vacaciones.jpg', tipo='foto',
         complices='Núcleo familiar · ejemplar canino',
         ubicacion='Mirador costero · periodo vacacional',
         sello='CÁM 32 · 19:21:40',
         informe='Desplazamiento vacacional del núcleo familiar a un enclave costero. '
                 'Seis sujetos y un perro. Se señala que el padre del objetivo, militar '
                 'en activo, porta una riñonera cuyo contenido no ha podido '
                 'establecerse. El volumen es compatible con documentación clasificada, '
                 'con un dispositivo de comunicaciones cifradas o con las llaves del '
                 'coche. Se solicita seguimiento de la riñonera.'),

    dict(archivo='Familia/6-29-cumpleanos.jpg', tipo='foto',
         complices='Núcleo familiar',
         ubicacion='Domicilio familiar · vigésimo noveno cumpleaños',
         sello='CÁM 33 · 22:03:12',
         informe='Celebración del año anterior al que nos ocupa. Se documenta un brazo '
                 'de gitano con vela numérica en lugar de tarta convencional. El '
                 'objetivo sonríe de forma distinta a como sonríe en los actos públicos. '
                 'El analista deja constancia de esa diferencia sin saber qué hacer con '
                 'ella.'),

    dict(archivo='Familia/7-hermano-pequeno.jpg', tipo='foto',
         complices='Hermano menor del objetivo',
         ubicacion='Domicilio familiar · archivo histórico',
         sello='ARCHIVO HISTÓRICO · ORIGEN ANALÓGICO',
         informe='Material analógico anterior a nuestro periodo de vigilancia. El '
                 'objetivo, de corta edad y con el pelo recogido en dos coletas, '
                 'sostiene a un recién nacido con una seriedad impropia de la situación. '
                 'Primera custodia documentada. Primera vez que alguien le confía algo '
                 'importante.'),

    dict(archivo='Familia/8-25-cumpleanos.jpg', tipo='foto',
         complices='Núcleo familiar',
         ubicacion='Domicilio familiar · vigésimo quinto cumpleaños',
         sello='CÁM 34 · 21:40:27',
         informe='Celebración del vigésimo quinto aniversario. Tarta de chocolate con '
                 'velas numéricas. Nuestro departamento dispone de registros de cinco '
                 'cumpleaños consecutivos del objetivo. En todos ellos aparece rodeada. '
                 'No hemos encontrado ni uno solo en que esté sola.'),

    dict(archivo='Familia/9-chester.jpg', tipo='foto',
         complices='Ejemplar canino "Chester"',
         ubicacion='Domicilio familiar',
         sello='CÁM 35 · 20:12:09',
         informe='Segundo ejemplar canino documentado en el entorno del objetivo. El '
                 'animal es sostenido en brazos en el interior del domicilio. Se '
                 'confirma un patrón: el objetivo coge en brazos a todo perro que se le '
                 'pone a tiro, sin distinción de tamaño ni de voluntad del animal.'),

    dict(archivo='Familia/9-hermanos.jpg', tipo='foto',
         complices='Hermanos del objetivo · ejemplar canino "Chester"',
         ubicacion='Domicilio familiar · archivo histórico',
         sello='ARCHIVO HISTÓRICO · ORIGEN ANALÓGICO',
         informe='Los tres hermanos posan con el animal en una imagen de varios años de '
                 'antigüedad. El contraste con el material reciente permite establecer '
                 'la continuidad del núcleo a lo largo del tiempo. Nada se ha roto por '
                 'el camino. Dato anotado con cierta envidia profesional.'),

    dict(archivo='Familia/10-manifestacion.jpg', tipo='foto',
         complices='Tres cómplices sin identificar',
         ubicacion='Concentración en vía pública',
         sello='CÁM 36 · 13:55:30',
         informe='El objetivo aparece en el seno de una concentración multitudinaria, '
                 'rodeado de banderas. Nuestro servicio solicitó determinar la '
                 'naturaleza de la convocatoria y la posición del objetivo en ella. El '
                 'analista de campo responde que había demasiada gente sonriendo como '
                 'para que fuera algo preocupante.'),

    dict(archivo='Familia/11-llegada-mali.jpg', tipo='foto',
         complices='Padre del objetivo (regreso de misión)',
         ubicacion='Recepción de unidad desplegada · regreso de Malí',
         sello='CÁM 37 · 10:48:14',
         informe='Regreso del padre del objetivo tras un despliegue internacional en '
                 'Malí. La imagen recoge el momento exacto del reencuentro y, con él, la '
                 'confirmación que esta agencia llevaba meses persiguiendo: la '
                 'inspectora mantiene acceso directo a un militar recién llegado de zona '
                 'de operaciones. Lo que se dijeron en ese abrazo no figura en ninguna '
                 'grabación. Se da por confirmado que el objetivo guarda secretos y que '
                 'esos secretos van contra Rusia.'),

]
