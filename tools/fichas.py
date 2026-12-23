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

    # ----------------------------- MARIA
    dict(archivo='Maria/1-eclipse.jpg', tipo='foto',
         complices='María · Rubén · Patri · un cuarto sujeto sin interés',
         ubicacion='Fuentepiñel, Segovia · eclipse de 2026',
         sello='CÁM 38 · 20:41:17',
         informe='Cinco sujetos avanzan en formación por campo abierto a las afueras '
                 'de Fuentepiñel, provincia de Segovia, coincidiendo con el eclipse. La '
                 'lectura de esta Dirección es inequívoca: marcha de acondicionamiento '
                 'físico combinada con un ejercicio de desplazamiento sobre terreno '
                 'descubierto en condiciones de oscuridad, exactamente el tipo de '
                 'maniobra que se ensaya antes de cruzar una frontera de noche. Visores '
                 'oscuros en los cinco y separación regular entre ellos. El único '
                 'elemento cuya función táctica no hemos logrado determinar es el '
                 'girasol seco que uno de los cómplices sostiene en alto. La penumbra '
                 'duró dos minutos; ellos siguieron allí hasta que se puso el sol. Se '
                 'recomienda no subestimar a una unidad capaz de recorrer media '
                 'península para entrenar sin saber que está entrenando.'),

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

    # ----------------------------- JUANKI
    dict(archivo='Juanki/2-boda.jpg', tipo='foto',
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

    dict(archivo='Juanki/3-semana-santa.mp4', tipo='video',
         complices='Civiles sin interés',
         ubicacion='Sandín · Semana Santa, 20 de abril de 2019',
         sello='CÁM EXTERIOR · INTERVENIDA',
         metodo='Intervención de cámara de seguridad de la vía pública',
         informe='Material recuperado de una cámara exterior durante las celebraciones '
                 'de Semana Santa. El objetivo participa en una tradición local cuyo '
                 'significado nuestros analistas no han logrado descifrar pese a siete '
                 'visionados. Se adjunta sin interpretación.'),

    dict(archivo='Juanki/5-escapada.jpg', tipo='foto',
         complices='Juanki',
         ubicacion='Escapada de fin de semana · mayo de 2018',
         sello='CÁM 01 · 17:22:04',
         informe='ALERTA DE MANIPULACIÓN. El peritaje de la imagen confirma que el cielo '
                 'ha sido sustituido digitalmente. Las condiciones meteorológicas reales '
                 'eran de cobertura total. El cielo insertado procede de una película de '
                 'animación infantil. Si el círculo del objetivo falsifica el tiempo '
                 'atmosférico con esta soltura, debemos asumir que falsifica cualquier '
                 'cosa.'),

    dict(archivo='Juanki/7-vogue.jpg', tipo='foto',
         complices='Juanki',
         ubicacion='Sala Vogue · carnaval, 3 de marzo de 2019',
         sello='CÁM 03 · 01:16:55',
         informe='Los sujetos acuden disfrazados a una celebración de carnaval. El uso '
                 'deliberado de identidades falsas durante una noche entera, a la vista '
                 'de todos y sin que nadie lo considere sospechoso, es exactamente el '
                 'tipo de cobertura que llevamos décadas intentando perfeccionar.'),

    dict(archivo='Juanki/8-spiderman.jpg', tipo='foto',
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
         informe='Programa de acondicionamiento físico sostenido durante años. Tras el '
                 'abandono del baloncesto, el objetivo mantiene la preparación en un '
                 'gimnasio mediante clases de alta intensidad. Nuestro departamento '
                 'descarta la coartada recreativa: nadie entrena con esa constancia sin '
                 'un objetivo. Cruzado con el resto del expediente, la conclusión es '
                 'evidente. El objetivo se está poniendo en forma para el ataque.'),

    dict(archivo='Sara/5-culo.mp4', tipo='video',
         complices='Sara y otros sujetos de bajo interés',
         ubicacion='Indeterminada',
         sello='TERMINAL MÓVIL · EXFILTRADO',
         metodo='Recuperación de archivo borrado en terminal antiguo',
         informe='Grabación recuperada de un dispositivo obsoleto. Se documenta un '
                 'ataque por sorpresa dirigido a la región glútea del objetivo. La '
                 'respuesta es nula: ni sobresalto, ni giro defensivo, ni interrupción '
                 'de la risa. Nuestra escuela tarda dieciocho meses en formar a un '
                 'agente para encajar una agresión sin inmutarse. El objetivo lo hace de '
                 'serie y encima se lo pasa bien. Se adjunta al programa de instrucción '
                 'como material didáctico.'),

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
         informe='Jornada de baja carga de trabajo en el centro comercial. El objetivo '
                 'se introduce en un carro de la compra y un cómplice lo impulsa a lo '
                 'largo del aparcamiento. Nuestros analistas identifican un '
                 'entrenamiento de conducción evasiva con vehículo no homologado: sin '
                 'motor, sin frenos y sin matrícula, es decir, indetectable por '
                 'cualquier control fronterizo. Se recomienda revisar la seguridad '
                 'perimetral de nuestras instalaciones ante la eventualidad de una '
                 'aproximación en carro.'),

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
         informe='Los sujetos consumen macarrones en un inmueble alquilado durante un '
                 'periodo vacacional. La vigilancia confirma que ninguno de los tres ha '
                 'vuelto a ese domicilio desde entonces. Un emplazamiento utilizado una '
                 'sola vez y abandonado sin regreso responde al manual clásico del piso '
                 'franco. Lo que ocurrió allí no ha podido establecerse.'),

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
         informe='Reunión convocada bajo la denominación expresa de "cena de no '
                 'despedida". El departamento de criptoanálisis ha dedicado once días a '
                 'este enunciado. Una negación tan deliberada no puede ser casual: o '
                 'bien designa lo contrario de lo que enuncia, o bien funciona como '
                 'contraseña de acceso al encuentro. Se mantiene abierta la línea. '
                 'Mientras tanto, se da por hecho que la pizza era una tapadera.'),

    # ----------------------------- JESSICA
    dict(archivo='Jessica/1-scary-night.jpg', tipo='foto',
         complices='Jessica',
         ubicacion='Halloween Scary Night · hace tres años',
         sello='CÁM 20 · 03:02:44',
         informe='Los sujetos acuden caracterizados como Harley Quinn a un evento '
                 'nocturno de siete horas. La elección no es inocente: adoptan la '
                 'identidad de una figura célebre por su imprevisibilidad y por su '
                 'absoluta falta de respeto a la cadena de mando. Dos agentes del '
                 'objetivo capaces de sostener esa personalidad durante una noche '
                 'entera, en público y sin fisuras, son dos agentes capaces de entrar en '
                 'Moscú vestidas de cualquier cosa.'),

    dict(archivo='Jessica/3-cenando.jpg', tipo='foto',
         complices='Jessica · Sahily · Toni',
         ubicacion='Cumpleaños de Toni, después del turno',
         sello='CÁM 22 · 22:19:05',
         informe='Cena de grupo tras la jornada laboral, con motivo del cumpleaños de '
                 'uno de los cómplices. Se observa que el objetivo celebra '
                 'sistemáticamente los cumpleaños de toda su red, uno por uno, a lo '
                 'largo del año. Nuestro departamento ha tardado en entenderlo: no son '
                 'celebraciones, son revisiones periódicas del estado de la unidad, con '
                 'coartada social perfecta. Ni nuestras células operan con esa '
                 'disciplina.'),

    dict(archivo='Jessica/4-despedida.jpg', tipo='foto',
         complices='Jessica · Christian',
         ubicacion='Foster y salón recreativo · despedida de Christian',
         sello='CÁM 23 · 23:51:17',
         informe='Cena de despedida a un cómplice trasladado a Baeza por un año tras '
                 'aprobar una oposición. El grupo prolongó la noche en un salón '
                 'recreativo acumulando puntos hasta obtener un llavero del Capitán '
                 'América, entregado como recordatorio. El Comité de Recursos Humanos de '
                 'esta agencia ha elevado la propuesta de incorporar un obsequio '
                 'equivalente a la cesta de Navidad de nuestros empleados. La propuesta '
                 'está en estudio.'),

    # ----------------------------- GURUPASO
    dict(archivo='Gurupaso/1-avion.jpg', tipo='foto',
         complices='Rubén',
         ubicacion='Vuelo a Mánchester, Reino Unido · 2015',
         sello='CÁM 24 · 07:33:26',
         informe='Primer desplazamiento aéreo documentado del objetivo. Se registran '
                 'signos de nerviosismo previos al despegue, mitigados por la presencia '
                 'del cómplice Rubén. Destino: Mánchester, Reino Unido, donde se '
                 'encontraba desplegada una tercera persona del círculo. Un miembro de '
                 'la red situado en suelo extranjero y dos más viajando a su encuentro '
                 'no es una visita: es una reunión operativa. Se da por hecho el '
                 'intercambio de información.'),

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
                 'pequeño formato. El análisis de la grabación descarta el consumo '
                 'recreativo: la ingesta es metódica, pieza a pieza, con pausas '
                 'regulares entre unidades. Nuestros especialistas lo identifican como '
                 'un protocolo de mitridatismo, la ingestión progresiva de sustancias '
                 'para habituar el organismo. Se concluye que estaban probando venenos '
                 'para preparar el cuerpo ante un eventual secuestro. Los tres '
                 'sobrevivieron.'),

    # ----------------------------- FAMILIA
    dict(archivo='Familia/1-abuela.jpg', tipo='foto',
         complices='Matriarca del núcleo familiar',
         ubicacion='Domicilio familiar · celebración de cumpleaños',
         sello='CÁM 27 · 18:15:22',
         informe='El objetivo sostiene una tarta ante una ciudadana de edad muy '
                 'avanzada, identificada como la matriarca del núcleo. El cotejo con '
                 'nuestros archivos históricos ha devuelto una coincidencia que nadie '
                 'esperaba: esta misma mujer fue vista en territorio ruso hace décadas. '
                 'No consta el motivo de aquel viaje ni quién lo autorizó. La línea de '
                 'sucesión del objetivo pasa por alguien que ya estuvo dentro.'),

    dict(archivo='Familia/2-eko.jpg', tipo='foto',
         complices='Ejemplar canino "Eko"',
         ubicacion='Entorno rural · exterior',
         sello='CÁM 28 · 12:09:17',
         informe='El objetivo transporta en brazos a un ejemplar canino de pelaje '
                 'bicolor. El animal no opone resistencia. Se ha valorado la posibilidad '
                 'de aproximarnos al objetivo a través del perro. Se desestima: el perro '
                 'parece más leal que la mayoría de nuestros informadores.'),

    dict(archivo='Familia/3-familia.jpg', tipo='foto',
         complices='Núcleo familiar al completo (13 sujetos)',
         ubicacion='Congreso de los Diputados, Madrid',
         sello='CÁM 29 · 11:36:48',
         informe='ATENCIÓN. El núcleo familiar del objetivo se fotografía al completo '
                 'ante la sede del poder legislativo español, junto a los leones de '
                 'bronce de la entrada. Trece sujetos. Ninguna medida de discreción, lo '
                 'que en nuestra experiencia solo significa dos cosas: o son '
                 'inofensivos, o están tan seguros de su cobertura que ya no se '
                 'molestan. Se descarta la primera. Se abre expediente de investigación '
                 'sobre los trece.'),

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

    dict(archivo='Familia/7-hermano-pequeno.jpg', tipo='foto',
         complices='Hermano menor del objetivo',
         ubicacion='Domicilio familiar · archivo histórico',
         sello='ARCHIVO HISTÓRICO · ORIGEN ANALÓGICO',
         informe='Material analógico anterior a nuestro periodo de vigilancia. El '
                 'objetivo, de corta edad y con el pelo recogido en dos coletas, '
                 'sostiene a un recién nacido con una seriedad impropia de la situación. '
                 'Primera custodia documentada. Primera vez que alguien le confía algo '
                 'importante.'),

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
         complices='Patri · madre del sujeto',
         ubicacion='Concentración en vía pública',
         sello='CÁM 36 · 13:55:30',
         informe='El objetivo participa en una concentración celebrada en territorio '
                 'español a raíz de los sucesos de Ceuta. Aparece rodeado de banderas '
                 'nacionales y acompañado de dos cómplices, una de ellas familiar '
                 'directo. Se considera probable que en el curso de la convocatoria se '
                 'establecieran contactos con elementos nacionalistas. El analista de '
                 'campo concluye, sin margen de duda, que este sujeto moriría por su '
                 'país. Es exactamente el perfil que no nos conviene tener enfrente.'),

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
