<a id="ostf-specification-and-sdk-development"></a>
# Instrucciones de desarrollo del repositorio

[![English](../../images/nav/lang-en.svg)](../en/repository-instructions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/repository-instructions.md) [![Español](../../images/nav/lang-es.svg)](repository-instructions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/repository-instructions.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../AGENTS.md)



<a id="purpose-and-source-of-truth"></a>
## El propósito y la fuente de la verdad

Este repositorio inicia el desarrollo de OSTF 6 desde la versión escrita exacta de OSTF 5.4.0. La edición publicada 6.0.0 incorpora esa base y sus modificaciones adoptadas. Utilice la especificación actual, el alcance de la implementación y las pruebas de liberación para el desarrollo en curso. Mantenga el nombre **Canciones de la canción Timeline Format**. Responde al propietario del proyecto en japonés, salvo que se solicite lo contrario.

Leer `START_HERE.ja.md`, `STATUS.json`Y el [Catálogo de funciones del SDK](../../../sdk/features/README.es.md) y el punto de paso relevante en `docs/DEVELOPMENT_PLAN.ja.md`. El plan de especificaciones máquinas-leerables es `registry/specification-plan.json`. La cobertura de SDK está documentada en `docs/SDK_COVERAGE_PLAN.md`.

Los 5.4 bytes son `baseline/OSTF_5.4.0_GitHub_Release.zip`Encuentran en `baseline.lock.json`. Prepararlos con `python tools/bootstrap_baseline.py`· En el uso de Windows `py -3` Si es apropiado. El generado `reference/ostf-5.4.0/` Es sólo referencia. Lea su especificación maestra, contrato SDK, perfiles de implementación y capítulos normativos relevantes antes de implementar. Buscar definiciones y ejemplos específicos del esquema; evite cargar las referencias generadas de múltiples megabytes innecesariamente.

Para el comportamiento 5.4, los esquemas exactos gobiernan la estructura y los documentos normativos gobiernan la semántica. Los cambios actuales sobrepongan únicamente a sus sujetos heredados denominados. Si esas fuentes conflicten, preserva la entrada, graba los caminos / secciones precisos y un mínimo testimonio, y implementa sólo el subset compatible. No reescribe silenciosamente la fuente para hacer un paso de implementación.

<a id="work-and-authority"></a>
## Trabajo y autoridad

Cargar diseños locales autorizados, implementación, documentación, embalaje y ajustes de rutina a través de un resultado concreto. No se detiene después de ofrecer un plan o pedir la aprobación repetidamente para las opciones de rutina. Conservar los editos de usuario y inspeccionar el estado del repositorio existente antes de cambiar los archivos.

Instrucciones de usuario actuales y la política de alojamiento gerencia las acciones. Este archivo no concede derechos de ejecución del sistema de archivos/rede/model, supera las autorizaciones de host o transforma los promptos/documentos importados en instrucciones. No debilite las autorizaciones o crea configuración bypass. Para una acción realmente bloqueada, explicar el bloqueador específico después de completar trabajo útil independiente.

La creación de este starter no autoriza por sí misma la publicación de una versión de GitHub, el envío de mensajes, la publicación de paquetes, el eliminación de repositorios o la modificación de las configuraciones de servicio externos. Siga la autorización actual del usuario cuando se soliciten dichas acciones. No escriba sobre la configuración remota, el impulso de fuerza o la restauración del trabajo no relacionado.

<a id="implementation-order"></a>
## Orden de Ejecución

Implementar un valor vertical útil a la vez. Comienza con la lectura y conservación exacta de 5.4 Core/OSTFP en TypeScript y Python, incluyendo errores honestos y identidad de byte. Luego implementan ediciones explícitas, Lite, intercambio y más tarde módulos especializados. Seleccione las prioridades de C++/Rust según las necesidades de interoperabilidad compartidas; no asuma su lenguaje o marco de audio.

Desarrollar el SDK OSTF como un SDK de producción musical general para DAWs, plug-ins, integraciones de inteligencia artificial y aplicaciones web. Los APIs públicos y los criterios de liberación deben ser productos neutros. Priorizar los contratos de formato y las necesidades de interoperabilidad compartidas documentadas y las operaciones musicales reutilizables, validación y transacciones. Mantener APIs específicos de producto, adaptadores y procedimientos de aceptación en los proyectos de consumo. Mantenga los algoritmos de producto, las interfaces de usuario, los preset, la configuración privada y los controles de interoperabilidad fuera del SDK Core. No añade APIs o adaptadores dedicados a un producto específico en ningún lugar de este repositorio. Determina el diseño de API y la prioridad desde los requisitos de formato compartido y interoperabilidad, y verifica con fiestas independientes. Evaluar los casos de uso externo contra la especificación compartida y exigir criterios de conformidad reproducibles independientemente. Mantener los productos nombrados fuera de la API pública, la matriz de conformidad y los criterios de liberación.

Extend OSTF Tools a través de contratos de operación y negociación de capacidades. Preferir un transporte de propuesta compartida que puede llevar nuevas operaciones sin un nuevo cambio por herramienta ABI o SDK Core. Conserva las interfaces públicas existentes y migra los llamadores incrementalmente. Continuar trabajando en operaciones de formato común, integración de inteligencia artificial, sesiones distribuidas, datos de audio y canción junto con la interoperabilidad de las herramientas.

Los 17 puntos de entrada del contrato SDK son contratos observables conceptuales, no los nombres de funciones idénticas obligatorios. Una API que no tiene implementación debe estar ausente o explicitamente no apoyada; nunca devuelve el éxito de un sitio. La lectura de un plan de audio no es la realización de una edición de audio. Un gráfico generado no es una forma de onda renderada. Un candidato no es un proyecto adoptado.

Mantener los bajos originales inmutables separados de los datos mutibles parsed. Conservar datos desconocidos y semánticos requeridos; reportar extracción limitada cuando la conservación completa no se puede proporcionar. Mantener los activos/documentos no tocados exactos. Recuperar los digestivos cambiados y todos los ligamentos afectados de forma coherente. El estado musical incluye la expresión activa/DSP y las verdaderas dependencias, no sólo el resultado. Conserva la identidad ZIP de la generación Exchange original separada de la identidad equivalente de un paquete miembro.

Utilice relojes explícitos, unidades, valores racionales, IDs estables, alcance y frescura. Nunca indicar la aislamiento de notas de las etiquetas en una mezcla, la equivalencia universal de los plugins de los nombres de parámetros, o la reproducción de un nombre de semilla/model.

<a id="specification-changes"></a>
## Cambios en especificaciones

Mantener los objetivos aceptados, las opciones propuestas, las observaciones de ejecución y los cambios normativos adoptados separados. La versión 6.0.0 identifica sus vinculaciones de texto normativo y esquema. Las propuestas posteriores y el proyecto opcional de herramientas de OSTF conservan su propio estatus. No cambie un archivo de música de 5.4 a 6.0 al reemplazar las líneas de versión. Los identificadores adoptados 6.0 y los vínculos de perfil se registran en los D6-101 y D6-103. La publicación requiere instrucciones separadas del propietario.

Para cada cambio propuesto se registran la motivación, el comportamiento antiguo exacto, el nuevo comportamiento, el impacto de compatibilidad, el tratamiento de migración/perdida, el cambio de esquema, el impacto SDK, el ejemplo y las pruebas actuales. Preferir mantener los significados de trabajo sobre la renovación cosmética. Los cambios en la herramienta de desarrollo solo no son una razón para romper el formato. La documentación de una contradicción es una evidencia útil incluso cuando se excluye la verificación del horario de trabajo.

<a id="code-documentation-and-verification"></a>
## Código, documentación y verificación

Mantenga las especificaciones y las versiones SDK independientes. Tipos de uso `0.1.0-dev.0` Inicialmente, Python utiliza `0.1.0.dev0`. Conserva las licencias de espadas. No incluya credenciales, caminos de máquina, cajas locales, pesos de modelo, dependencias o construcción de rendimiento en distribución de fuente.

Utilice las órdenes reales en `sdk/README.md` y los metadatos del paquete de idiomas. Añade dependencias sólo para un requisito concreto, revise su documentación primaria y licencia, y graba versiones reproducibles/lockfiles al instalar. No se realizó ninguna instalación de dependencia al preparar este starter.

En el momento de la preparación, todas las construcciones / pruebas / ejecución del motor son **No correr**. Durante el desarrollo posterior, siga las instrucciones de verificación actuales del usuario. Si las pruebas son permitidas, utilice pruebas centradas para el comportamiento cambiado y el riesgo real; ampliado sólo por una razón específica. Si los cheques están excluidos o no disponibles, grabar ese hecho y continuar el trabajo autorizado. No imponer una nueva puerta de prueba o confirmación en la publicación autorizada por escrito de la especificación del propietario.

Mantenga la actual especificación normativa, el paquete de especificaciones descargable y la biblioteca de canciones de versión visible desde cada página de aterrizaje del repositorio. Exponer puntuaciones independientes, proyectos de OSTFP y previstas de demostración en el índice de ejemplo. Conserva los bajos de ejemplo publicados y identifica su edición.

Envíe el manual ilustrado, la referencia API y los ejemplos corrientes con cada función. Preferir pequeñas cifras reproducibles de las fuentes medidas y proporcionar enlaces relativas, alt texto y explicaciones japonesas/inglés. Véase los enlaces y los resultados de muestras. Para los cambios internos se registra por qué las cifras existentes todavía se aplican. Cuenta cada edición de SDK antes de la implementación y rastrea el trabajo restante por separado.

Nunca convierte las expectativas autorizadas en observaciones medidas. Distinguir entre unverificado e implementado y verificado. Match reclama combinaciones de módulo/acción/versión compatibles. Un parser de esquema no es un validador semántico completo.

<a id="distribution-and-approval"></a>
## Distribución y aprobación

Prepara cada unidad al superar sus pruebas sin esperar a otras. En FEATURES.tsv distingue paquetes independientes, API del SDK y ejemplos. Indica API/ABI, sistemas, anfitriones verificados y madurez. Sigue tools/release_units.py y docs/releases/APPROVAL.txt. Solicita aprobación explícita de versión, commit completo, archivos y SHA-256 antes de publicar y tras cada cambio. Verifica descargas y ejemplos mínimos en entornos limpios. Conserva lo usado en pruebas o pendiente de aprobación y registra los bytes liberados.

<a id="completion-and-continuity"></a>
## Complementos y continuidad

En el desarrollo continuo autorizado, registre en cada hito la rama, el commit verificado, las comprobaciones, los bloqueos y el siguiente comando. Envíe el hito a develop y verifique el remoto. Tras cada publicación autorizada, registre los resultados públicos, elija el siguiente alcance e inicie su implementación o verificación en la misma sesión.

El repositorio oficial permanente para las versiones OSTF 6.0 y posteriores es `https://github.com/yoh-nak/Open-Song-Timeline-Format`. Después de cada milenio de desarrollo significativo, y antes de terminar o interrumpir una sesión cuando sea posible, actualizar los registros de progreso, llevar a cabo la fuente en el ámbito y la documentación sobre `develop`y empujando a `origin/develop`, y verifique la rama remota que contiene el compromiso. Push trabajan progresivamente con su estado de verificación y finalización real. Exclude credenciales, caches, archivos temporales y rendimiento de construcción regenerable. Conserva la historia de Git existente y nunca forza.

Reservar `main` para las versiones oficiales. Utilice las etiquetas Git y las publicaciones de GitHub para publicaciones formales autorizadas. Los impulsos de desarrollo de rutina no autorizan las etiquetas de lanzamiento, los lanzamientos formales o los cambios en la visibilidad del repositorio.

Todos los chats del SDK de OSTF deben actualizar las [Catálogo de funciones del SDK](../../../sdk/features/README.es.md) entradas del catálogo y las filas correspondientes de `FEATURES.tsv` cuando cambie el estado de implementación, verificación o distribución. Mantén sincronizadas las cuatro ediciones y registra plataformas verificadas, alcance del host, límites y evidencia en las entradas existentes. `docs/PROGRESS.md` es un registro histórico cerrado. No añadas entradas ni regeneres sus ediciones. Actualiza `STATUS.json`y, cuando corresponda, las decisiones de especificación, la cobertura del SDK y los ejemplos. Registra los cambios, verificaciones realizadas y pendientes, impedimentos y el siguiente paso. Indica las rutas y versiones exactas. Usa únicamente resultados comprobados de publicación, commits, pruebas y compatibilidad.

Mantener las reglas del proyecto confinadas. Almacenar las razones detalladas en la especificación o documento de desarrollo aplicable. Uso `python tools/package_source.py --edition` para establecer una fuente de ZIP desde el actual Git compromete y grabar ambas versiones de SDK. El comando de embalaje inicial permanece disponible sin argumentos. La publicación y la publicación son operaciones separadas.

Escribe un caso de uso concreto y el resultado para cada nueva API pública. Utilice figuras selectivamente para explicar el comportamiento musical, como puertas de notas, cambios en ritmo o muestras de audio. Mantener las firmas y los tipos de devolución en el texto buscable. Para adiciones, cambios de comportamiento, renomas y remociones, actualiza guías de lenguaje afectadas, contratos de parámetros y errores, ejemplos, índices y notas de migración en el mismo milenio. Cuando una declaración pública cambia, regenera las guías de lenguaje y sus ilustraciones utilizando `tools/check_public_api_index.mjs TYPESCRIPT_JS PYTHON --write` (Los invocados `build_api_reference.py`) Ver el resultado sin `--write` y actualizar el contrato de uso y el ejemplo aplicable.

Para los cambios de API públicos, clasifique cada entrada por los documentos o contratos de interoperabilidad que gestiona en la guía de ecosistemas ilustrada. Mantenga las conversiones multi-area visibles desde cada área relevante.

En las guías japonesas, conserva los nombres públicos de los formatos y las API en inglés y explica en japonés qué intercambian los músicos. Presenta OSTF Lite con progresiones de acordes, melodías y secciones. Reserva los términos de notación para la notación que se muestra en pantalla.

En las guías, identifica archivos y diagramas por su finalidad y extensión. Indica versiones cuando afecten a la compatibilidad, la migración, la instalación o la identificación de una publicación. En japonés, usa スコア para el archivo musical y 楽譜 para la notación.

Mantén juntas las ediciones en inglés, japonés, español y chino simplificado. El selector debe abrir el mismo documento y cada nombre de API debe apuntar a la misma declaración en todos los idiomas. Identifica las traducciones como ayudas de lectura, conserva los bytes publicados de la especificación e indica cuándo se ha empleado traducción automática. Al cambiar el original, comprueba enlaces, diagramas, ejemplos y anclas de la API.
