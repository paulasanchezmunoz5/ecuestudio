# Genera las páginas de soluciones (SEO) en castellano, inglés y francés, sitemap.xml y robots.txt.
# Uso (desde la carpeta de la web):  python3 generador/paginas.py
# El castellano está aquí (PAGES); el inglés y el francés en generador/paginas_i18n.py (mismos campos).
# Dominio propio: ecuestudio.com (desde 02-12-2026). Si cambia, cambiar BASE aquí y en index.html y volver a ejecutar.
import json, os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas_i18n import LANGS, OG_LOCALE, UI, FLOW as FLOW_TR, PAGES_TR, slug as slug_of, path as path_of, frtypo
BASE = "https://ecuestudio.com/"
HOY = "2026-12-05"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ARROW = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

STEPS = [
    ("Diagnóstico", "Una reunión para entender cómo se trabaja hoy: qué pasos hay, quién los hace y dónde se pierde tiempo."),
    ("Propuesta cerrada", "Alcance, plazo y presupuesto cerrados y por escrito antes de empezar."),
    ("Implantación", "Puesta en marcha, formación al equipo en su puesto de trabajo y ajustes durante las primeras semanas."),
]

PAGES = [
  dict(
    slug="optimizacion-de-procesos",
    nav="Optimización de procesos",
    title="Optimización de procesos para empresas | EcueStudio",
    desc="Especialistas optimizando procesos: analizamos cómo trabaja tu empresa, eliminamos pasos que sobran y creamos el sistema que lo sostiene.",
    eyebrow="Optimización de procesos",
    h1="Optimización de procesos para empresas",
    lead="Analizamos un proceso de principio a fin (un pedido, un encargo, una incidencia), medimos dónde se pierde el tiempo y lo rediseñamos con menos pasos. Después, si hace falta, creamos el sistema que lo hace funcionar.",
    visual="flow",
    signs=[
        "La misma información se apunta dos o tres veces: en papel, en un Excel y en un mensaje.",
        "Nadie sabe en qué punto está un pedido sin llamar o preguntar por WhatsApp.",
        "Cuando falta una persona concreta, el proceso se para porque solo ella sabe cómo va.",
        "Los errores se descubren tarde: cuando el cliente reclama o cuando ya no hay remedio.",
        "Dirección no tiene datos fiables para decidir: hay que montarlos a mano cada semana.",
        "El equipo dedica horas a tareas repetitivas que no aportan nada al cliente.",
    ],
    feats=[
        ("Mapa del proceso actual", "Dibujamos cada paso tal y como se hace hoy, con quién lo hace y cuánto tarda."),
        ("Detección de cuellos de botella", "Señalamos dónde se acumula el trabajo, dónde se repite y dónde aparecen los errores."),
        ("Proceso rediseñado", "Una versión con menos pasos, responsables claros y un único lugar donde está la información."),
        ("Plan de mejora priorizado", "Qué cambiar primero, por lo que más tiempo os quita, y qué puede esperar."),
        ("Automatización donde tiene sentido", "Avisos, recordatorios, informes y cálculos que hoy se hacen a mano."),
        ("Sistema a medida, si hace falta", "Cuando el proceso lo pide, lo construimos desde cero y lo conectamos con lo que ya usáis."),
    ],
    cmp=("Optimizar primero, programar después",
         ["Se programa lo que ya hacéis, con los mismos pasos de más.", "El programa obliga al equipo a cambiar su forma de trabajar.", "Se paga por funciones que nadie usa."],
         ["Primero se quitan los pasos que sobran.", "El sistema se diseña sobre el proceso ya mejorado.", "Solo se construye lo que el proceso necesita."],
         "Muchas veces la mejora más grande no es tecnológica: es dejar de hacer algo dos veces. Por eso empezamos siempre por el proceso."),
    faqs=[
        ("¿Qué es la optimización de procesos?", "Es revisar cómo se hace un trabajo de principio a fin (por ejemplo, desde que entra un pedido hasta que se entrega) y rediseñarlo para que tenga menos pasos, menos errores y menos esperas. El resultado es un proceso más rápido y más fácil de seguir para todo el equipo."),
        ("¿Por dónde empezamos?", "Por el proceso que más tiempo os quita. En la primera reunión lo identificamos juntos y decidimos si conviene analizar solo ese o varios a la vez."),
        ("¿Hace falta cambiar de programa de gestión?", "No. Vuestro ERP o programa de facturación (SAP, A3, Holded…) puede seguir funcionando. Optimizamos el proceso y, si hace falta un sistema nuevo, lo conectamos con lo que ya tenéis."),
        ("¿Cuánto cuesta?", "Depende del número de procesos y de si hay que construir un sistema. Tras la primera reunión os damos un precio cerrado y por escrito."),
    ],
  ),
  dict(
    slug="crm-a-medida",
    nav="CRM a medida",
    title="CRM a medida para empresas pequeñas | EcueStudio",
    desc="CRM a medida para empresas pequeñas y medianas: clientes, presupuestos, seguimiento y avisos en un solo sitio, diseñado para vuestro proceso comercial. Sin funciones que no usáis.",
    eyebrow="CRM a medida",
    h1="CRM a medida para empresas pequeñas",
    lead="Un CRM sencillo, diseñado para cómo vendéis vosotros: vuestros clientes, vuestros presupuestos y vuestro seguimiento en un solo sitio. Sin pagar por cien funciones que no usáis ni adaptar el equipo a un programa pensado para otros.",
    visual=("../img/ejemplo-encargos.jpg", "Ejemplo de sistema de encargos de clientes: pedidos que llegan por WhatsApp registrados con fecha, cliente y estado", "Ejemplo de lo que construimos: encargos de clientes que llegan por WhatsApp, ordenados y con su estado."),
    signs=[
        "Los datos de los clientes están repartidos entre el móvil de cada comercial, el correo y un Excel.",
        "Se olvidan presupuestos enviados porque nadie avisa de que hay que hacer seguimiento.",
        "Cuando un comercial se va, se lleva el historial de sus clientes.",
        "Habéis probado un CRM conocido y el equipo dejó de usarlo a las pocas semanas.",
        "No sabéis qué clientes compran menos que antes ni cuáles hace meses que no piden.",
        "Preparar el informe comercial del mes os cuesta una mañana entera.",
    ],
    feats=[
        ("Ficha única de cliente", "Datos, contactos, historial de pedidos, presupuestos y notas en una sola pantalla."),
        ("Presupuestos y seguimiento", "Cada presupuesto con su estado y un aviso cuando toca llamar o insistir."),
        ("Avisos automáticos", "Recordatorios por correo o en el móvil: clientes sin pedir, presupuestos caducados, renovaciones."),
        ("Desde el móvil", "Pensado para usarlo en la calle o en la tienda, no solo delante del ordenador."),
        ("Informes para dirección", "Ventas por cliente, por comercial o por producto, sin montar el Excel a mano."),
        ("Conectado con lo que usáis", "Con vuestro programa de facturación o ERP, el correo y el calendario."),
    ],
    cmp=("CRM genérico o CRM a medida",
         ["Muchas funciones pensadas para equipos comerciales grandes.", "Pantallas llenas de campos que nadie rellena.", "Cuota mensual por usuario que crece con el equipo.", "El equipo se adapta al programa."],
         ["Solo los campos y pasos que usáis de verdad.", "Pantallas simples que el equipo entiende a la primera.", "El sistema y los datos son vuestros.", "El programa se adapta a cómo vendéis."],
         "Si un CRM estándar os encaja, os lo diremos en la primera reunión. Un CRM a medida tiene sentido cuando vuestro proceso comercial tiene particularidades que un programa genérico no cubre bien."),
    faqs=[
        ("¿Qué es un CRM a medida?", "Es un programa para gestionar clientes, contactos, presupuestos y seguimiento comercial diseñado específicamente para vuestra empresa, en lugar de un programa estándar igual para todos. Incluye solo lo que necesitáis y se adapta a vuestra forma de vender."),
        ("¿Es mejor que un CRM conocido como HubSpot o Zoho?", "Depende. Los CRM conocidos funcionan muy bien para procesos comerciales estándar. Un CRM a medida compensa cuando el equipo no llega a usarlo porque es demasiado complejo, cuando vuestro proceso es particular o cuando necesitáis que hable con otros sistemas internos."),
        ("¿Podemos traer los clientes que ya tenemos en Excel?", "Sí. Importamos vuestros clientes, contactos e historial desde Excel o desde el programa que uséis ahora."),
        ("¿Cuánto cuesta un CRM a medida?", "Depende de lo que tenga que hacer. Tras la primera reunión os damos un precio cerrado y por escrito, sin cuota por usuario."),
    ],
  ),
  dict(
    slug="aplicacion-de-pedidos",
    nav="Aplicación de pedidos",
    title="Aplicación de pedidos y seguimiento de pedidos a medida | EcueStudio",
    desc="Aplicación de pedidos a medida para empresas: pedidos entre tiendas, obrador, almacén y clientes, con seguimiento del estado en tiempo real. Ejemplo real con capturas.",
    eyebrow="Pedidos y seguimiento",
    h1="Aplicación de pedidos con seguimiento en tiempo real",
    lead="Una aplicación para hacer, preparar y seguir pedidos: entre tiendas y obrador, entre delegaciones y almacén o entre vuestros clientes y vosotros. Cada pedido con su estado, sin llamadas ni mensajes para saber cómo va.",
    visual=("../img/sistema-obrador.jpg", "Aplicación de pedidos real: pantalla del obrador con la lista de pedidos de cada tienda, su estado y el detalle del pedido seleccionado", "Sistema real que hemos diseñado desde cero: pedidos entre tiendas y obrador (datos de demostración)."),
    signs=[
        "Los pedidos llegan por WhatsApp, por teléfono y en papel, y alguien los pasa a mano.",
        "Para saber si un pedido está preparado hay que llamar a alguien.",
        "Se repiten errores: cantidades mal apuntadas, productos que faltan, pedidos que se pierden.",
        "Cada tienda o cliente pide de una forma distinta y a horas distintas.",
        "No sabéis cuánto tarda de media un pedido ni dónde se retrasa.",
        "Preparar la producción o el reparto del día depende de sumar pedidos a mano.",
    ],
    feats=[
        ("Pedido en pocos toques", "Desde el móvil o la tablet, con el catálogo de cada tienda o cliente y los pedidos habituales a un toque."),
        ("Estado en tiempo real", "Recibido, en preparación, preparado y entregado. Todos ven lo mismo, al momento."),
        ("Pantalla de preparación", "El obrador o el almacén ve qué preparar, por orden y con el detalle de cada pedido."),
        ("Avisos", "Pedidos fuera de hora, cambios de última hora o productos sin stock, avisados al instante."),
        ("Totales de producción", "La suma de todo lo pedido para el día, lista para producir o preparar."),
        ("Datos para dirección", "Pedidos del día, porcentaje servido completo y tiempos medios de preparación."),
    ],
    cmp=("Por qué una aplicación de pedidos a medida",
         ["Los programas de pedidos genéricos están pensados para tiendas online o para comerciales.", "No encajan con pedidos internos entre tiendas, obrador o almacén.", "Obligan a trabajar con sus pasos."],
         ["Diseñada para vuestro circuito de pedidos real.", "Funciona en el móvil, la tablet y el ordenador que ya tenéis.", "Puede conectarse con vuestro ERP o programa de facturación."],
         "En la portada podéis ver capturas de una aplicación de pedidos real que hemos diseñado desde cero para una empresa con tiendas y obrador propio."),
    faqs=[
        ("¿Qué es una aplicación de seguimiento de pedidos?", "Es un sistema donde se registran los pedidos y se ve en todo momento en qué estado están: recibido, en preparación, preparado o entregado. Así nadie tiene que llamar ni escribir para saber cómo va un pedido."),
        ("¿Sirve para pedidos internos entre tiendas y obrador o almacén?", "Sí, es justo el ejemplo real que mostramos: cada tienda hace su pedido desde la tablet o el móvil y el obrador lo ve al momento, con el detalle y el estado de cada uno."),
        ("¿Se puede conectar con nuestro ERP?", "Sí. Vuestro ERP (SAP, A3, Holded…) puede seguir por detrás y la aplicación de pedidos se conecta con él para no apuntar nada dos veces."),
        ("¿Cuánto cuesta?", "Depende de cuántos puntos hacen pedidos y de qué tiene que hacer el sistema. Tras la primera reunión os damos un precio cerrado y por escrito."),
    ],
  ),
  dict(
    slug="control-de-stock",
    nav="Control de stock",
    title="Programa de control de stock e inventario a medida | EcueStudio",
    desc="Programa de control de stock e inventario a medida: existencias en tiempo real, avisos de mínimos y propuestas de compra automáticas. Para distribuidoras, comercios y obradores.",
    eyebrow="Stock e inventario",
    h1="Programa de control de stock e inventario a medida",
    lead="Saber qué queda de cada producto sin contar a mano, recibir un aviso antes de quedaros sin algo y tener la propuesta de compra preparada. Diseñado para vuestro almacén y vuestra forma de comprar.",
    visual=("../img/ejemplo-stock.jpg", "Ejemplo de programa de control de stock: existencias por producto, avisos de mínimo y propuesta de compra a proveedores", "Ejemplo de lo que construimos: stock y compras para una distribuidora."),
    signs=[
        "El stock real no coincide con el del programa y hay que contar a mano.",
        "Os quedáis sin un producto y os enteráis cuando un cliente lo pide.",
        "Compráis de más por miedo a quedaros cortos y el dinero se queda en el almacén.",
        "Los pedidos a proveedores se preparan a ojo, mirando estanterías.",
        "Hay caducidades o lotes que se controlan en una libreta.",
        "Varios almacenes o tiendas y nadie sabe qué hay en cada uno.",
    ],
    feats=[
        ("Existencias en tiempo real", "Cada entrada, venta o traspaso actualiza el stock al momento."),
        ("Mínimos y avisos", "Cada producto con su mínimo; aviso automático antes de quedaros sin él."),
        ("Propuesta de compra", "El sistema prepara el pedido a cada proveedor según consumo y mínimos."),
        ("Varios almacenes", "Stock por almacén, tienda o furgoneta, y traspasos entre ellos."),
        ("Lotes y caducidades", "Para quien lo necesita: qué caduca primero y qué hay que sacar antes."),
        ("Inventario con el móvil", "Recuentos rápidos con el móvil, con lector de códigos si hace falta."),
    ],
    cmp=("Por qué un control de stock a medida",
         ["Los programas genéricos de stock piden mucha configuración y muchos campos.", "No suelen encajar con unidades, formatos o mermas particulares.", "El equipo acaba volviendo al Excel."],
         ["Solo los datos que de verdad controláis.", "Adaptado a vuestras unidades, formatos y proveedores.", "Conectado con ventas y facturación para no apuntar nada dos veces."],
         "Si ya tenéis un ERP con módulo de almacén, podemos crear una herramienta más sencilla para el día a día que trabaje con él por detrás."),
    faqs=[
        ("¿Qué hace un programa de control de stock?", "Registra las entradas y salidas de cada producto para saber en todo momento cuánto queda, avisa cuando algo baja del mínimo y ayuda a preparar las compras a proveedores."),
        ("¿Funciona con varios almacenes o tiendas?", "Sí. Cada almacén, tienda o vehículo tiene su stock y se pueden hacer traspasos entre ellos."),
        ("¿Se conecta con nuestro programa de facturación?", "Sí. Lo conectamos para que las ventas y las compras descuenten y sumen stock solas."),
        ("¿Cuánto cuesta?", "Depende del número de productos, almacenes y conexiones. Tras la primera reunión os damos un precio cerrado y por escrito."),
    ],
  ),
  dict(
    slug="gestion-de-turnos",
    nav="Gestión de turnos",
    title="Aplicación para gestionar turnos de personal | EcueStudio",
    desc="Aplicación a medida para gestionar turnos y horarios de personal: cuadrantes en minutos, cambios desde el móvil y control de horas. Para restaurantes, comercios y equipos con turnos.",
    eyebrow="Turnos de personal",
    h1="Aplicación para gestionar turnos de personal",
    lead="El cuadrante semanal en minutos, los cambios pedidos y aprobados desde el móvil y las horas de cada persona controladas. Diseñada para vuestros locales, vuestros puestos y vuestras reglas.",
    visual=("../img/ejemplo-turnos.jpg", "Ejemplo de aplicación de turnos: cuadrante semanal por persona y puesto, horas planificadas, coste de personal y aviso de falta de personal", "Ejemplo de lo que construimos: turnos para un grupo de restaurantes."),
    signs=[
        "El cuadrante se hace en un Excel o en papel y cuesta horas cada semana.",
        "Los cambios de turno se piden por WhatsApp y alguien se entera tarde.",
        "Os dais cuenta de que falta gente en un turno cuando ya ha empezado.",
        "Nadie sabe cuántas horas lleva cada persona hasta final de mes.",
        "Con varios locales, mover personal de uno a otro es un lío.",
        "El coste de personal de la semana no se sabe hasta que llegan las nóminas.",
    ],
    feats=[
        ("Cuadrante en minutos", "Plantillas por local y puesto, y turnos que se repiten de una semana a otra."),
        ("Cambios desde el móvil", "Cada persona pide cambios o días libres; el responsable los aprueba con un toque."),
        ("Avisos de cobertura", "Si falta alguien en un turno, aviso y sugerencia de quién puede cubrirlo."),
        ("Control de horas", "Horas planificadas y realizadas por persona, para no pasaros ni quedaros cortos."),
        ("Coste de personal", "El coste estimado de la semana mientras hacéis el cuadrante."),
        ("Varios locales", "Cada local con su cuadrante y personal compartido entre ellos."),
    ],
    cmp=("Por qué una aplicación de turnos a medida",
         ["Las apps genéricas de turnos cobran por empleado y mes.", "No siempre encajan con vuestras reglas: descansos, polivalencias, festivos.", "Hacen muchas cosas que no necesitáis."],
         ["Vuestras reglas de turnos, tal cual.", "Pensada para el móvil del equipo, sin formación larga.", "Se puede conectar con la gestoría o con el control horario que ya uséis."],
         "Si una aplicación de turnos estándar os sirve, os lo diremos. A medida compensa cuando vuestras reglas o vuestros locales no encajan en las opciones estándar."),
    faqs=[
        ("¿Para qué tipo de empresas sirve?", "Para cualquier equipo que trabaje por turnos: restaurantes, comercios, obradores, clínicas, residencias, servicios de limpieza o mantenimiento."),
        ("¿El equipo necesita instalar algo?", "No hace falta instalar nada: funciona desde el navegador del móvil y se puede añadir a la pantalla de inicio como una app."),
        ("¿Sustituye al registro de jornada?", "Puede incluirlo o conectarse con el sistema de control horario que ya tengáis. Lo vemos en la primera reunión."),
        ("¿Cuánto cuesta?", "Depende del número de locales, personas y reglas. Tras la primera reunión os damos un precio cerrado y por escrito, sin cuota por empleado."),
    ],
  ),
  dict(
    slug="partes-de-trabajo",
    nav="Partes de trabajo y averías",
    title="App de partes de trabajo y gestión de averías | EcueStudio",
    desc="App a medida para servicios técnicos: avisos y averías con prioridad, asignación de técnicos, partes de trabajo desde el móvil con fotos y firma, y aviso al cliente.",
    eyebrow="Avisos, averías y partes de trabajo",
    h1="App de partes de trabajo y gestión de averías",
    lead="Cada aviso entra con su prioridad, se asigna al técnico adecuado y el parte de trabajo se cierra desde el móvil, con fotos y firma del cliente. La oficina ve todo en directo y el cliente sabe cuándo llegáis.",
    visual=("../img/ejemplo-averias.jpg", "Ejemplo de app de gestión de averías: avisos ordenados por prioridad, técnicos en ruta en el mapa y aviso al cliente", "Ejemplo de lo que construimos: avisos y averías para un servicio técnico."),
    signs=[
        "Los avisos llegan por teléfono, correo y WhatsApp, y alguno se pierde.",
        "Los partes de trabajo se rellenan en papel y se pasan a mano al final del día.",
        "Desde la oficina no sabéis dónde está cada técnico ni qué le queda.",
        "Los urgentes se mezclan con las revisiones y se atienden tarde.",
        "Facturar un trabajo tarda días porque falta el parte o las horas.",
        "El cliente llama varias veces para saber cuándo llegáis.",
    ],
    feats=[
        ("Avisos con prioridad", "Cada aviso con su urgencia y su plazo, ordenados para que lo urgente vaya primero."),
        ("Asignación de técnicos", "Por zona, especialidad o disponibilidad, con la ruta del día en el móvil."),
        ("Parte de trabajo en el móvil", "Horas, materiales, fotos y firma del cliente, sin papel."),
        ("Aviso al cliente", "Mensaje automático cuando el técnico va de camino y cuando el trabajo está cerrado."),
        ("Mantenimientos programados", "Revisiones periódicas que se crean solas en su fecha."),
        ("Listo para facturar", "Cada parte cerrado pasa a facturación con sus horas y materiales."),
    ],
    cmp=("Por qué una app de partes de trabajo a medida",
         ["Las apps genéricas de servicio técnico cobran por técnico y mes.", "Sus partes no siempre recogen lo que vosotros necesitáis.", "Cuesta conectarlas con vuestra facturación."],
         ["Partes con vuestros campos, materiales y tarifas.", "Prioridades y plazos según vuestros contratos.", "Conectada con vuestro programa de facturación."],
         "Si una herramienta estándar os encaja, os lo diremos en la primera reunión."),
    faqs=[
        ("¿Qué es una app de partes de trabajo?", "Es una aplicación en la que cada técnico registra desde el móvil el trabajo hecho: horas, materiales, fotos y la firma del cliente. Sustituye al parte en papel y llega al momento a la oficina."),
        ("¿Funciona sin cobertura?", "Se puede preparar para que el técnico rellene el parte sin conexión y se envíe solo en cuanto vuelva la cobertura."),
        ("¿Se pueden programar mantenimientos periódicos?", "Sí. Las revisiones anuales o mensuales se crean solas en su fecha y se asignan como cualquier otro aviso."),
        ("¿Cuánto cuesta?", "Depende del número de técnicos y de lo que tenga que hacer el sistema. Tras la primera reunión os damos un precio cerrado y por escrito."),
    ],
  ),
  dict(
    slug="digitalizar-procesos",
    nav="Digitalizar procesos",
    title="Digitalizar procesos de empresa: del Excel y el WhatsApp a un sistema | EcueStudio",
    desc="Digitalizamos los procesos de tu empresa: del papel, el WhatsApp y el Excel a un único sistema diseñado desde cero, fácil para el equipo y conectado con lo que ya usáis.",
    eyebrow="Digitalización de procesos",
    h1="Digitalizar procesos: del papel, el WhatsApp y el Excel a un sistema",
    lead="Si vuestra empresa funciona con hojas de cálculo, grupos de WhatsApp y libretas, no os hace falta un programa enorme. Os hace falta un sistema sencillo, diseñado para vuestro proceso, que el equipo use desde el primer día.",
    visual=("../img/sistema-direccio.jpg", "Pantalla de dirección de un sistema real: pedidos de hoy, porcentaje servido completo, tiempo medio y pedidos por estado", "Sistema real que hemos diseñado desde cero: pantalla de dirección (datos de demostración)."),
    signs=[
        "Hay un Excel tan importante que si se rompe se para la empresa.",
        "Varias personas trabajan sobre copias distintas del mismo archivo.",
        "La información importante está en grupos de WhatsApp y se pierde entre mensajes.",
        "Hay que preguntar a alguien concreto para saber cómo va cualquier cosa.",
        "Se apuntan en papel cosas que luego alguien pasa al ordenador.",
        "Queréis digitalizaros pero no sabéis por dónde empezar.",
    ],
    feats=[
        ("Un único sitio para la información", "Todo el equipo trabaja sobre los mismos datos, actualizados al momento."),
        ("Del Excel a pantallas sencillas", "Formularios y listas pensados para cada puesto, sin fórmulas que se rompen."),
        ("Del WhatsApp a avisos ordenados", "Los avisos importantes llegan a quien tienen que llegar, y quedan registrados."),
        ("Del papel al móvil", "Lo que hoy se apunta en una libreta se apunta en el móvil, una sola vez."),
        ("Permisos por persona", "Cada uno ve y cambia solo lo que le toca."),
        ("Datos para decidir", "Cuadros de mando que se actualizan solos, sin montar informes a mano."),
    ],
    cmp=("Digitalizar no es comprar un programa",
         ["Comprar un programa grande y obligar al equipo a cambiar todo de golpe.", "Meses de configuración y formación.", "Funciones que nadie usa."],
         ["Empezar por el proceso que más tiempo os quita.", "Un sistema que el equipo entiende a la primera.", "Crecer después, proceso a proceso, con presupuesto cerrado en cada paso."],
         "Primero optimizamos el proceso y después lo digitalizamos. Digitalizar un proceso con pasos de más solo hace que los pasos de más vayan más rápido."),
    faqs=[
        ("¿Qué significa digitalizar un proceso?", "Pasar un trabajo que hoy se hace con papel, mensajes o archivos sueltos a un sistema donde la información se apunta una vez, todos la ven actualizada y las tareas repetitivas se hacen solas."),
        ("¿Podemos aprovechar nuestros Excel actuales?", "Sí. Importamos los datos de vuestros Excel y usamos su estructura como punto de partida para diseñar el sistema."),
        ("Mi equipo no es de ordenadores. ¿Lo usará?", "Está pensado para eso: botones grandes, pocos pasos y en el móvil o la tablet que ya tenéis. Lo explicamos con el equipo delante."),
        ("¿Cuánto cuesta?", "Depende de los procesos que haya que digitalizar. Tras la primera reunión os damos un precio cerrado y por escrito."),
    ],
  ),
]

FLOW = '''<div class="frame"><div class="flow" role="img" aria-label="Ejemplo de proceso de pedido antes y después de optimizarlo: de siete pasos a tres">
<div><h3>Antes</h3><ol><li>Pedido por WhatsApp</li><li>Se apunta en papel</li><li class="x">Se pasa a un Excel</li><li class="x">Llamada para confirmar</li><li class="x">Se reenvía al obrador</li><li>Se prepara</li><li class="x">Se avisa por teléfono</li></ol></div>
<div class="after"><h3>Después</h3><ol><li>La tienda pide desde el móvil</li><li>El obrador lo ve y lo prepara</li><li>Todos ven el estado al momento</li></ol></div>
</div><figcaption>Ejemplo ilustrativo: un pedido entre tienda y obrador, antes y después de optimizar el proceso.</figcaption></div>'''

DIMS = {"sistema-obrador.jpg": (2400, 1500), "sistema-direccio.jpg": (2400, 1500)}
for _n in ("encargos", "stock", "turnos", "averias"): DIMS[f"ejemplo-{_n}.jpg"] = (1292, 1204)

def e(s): return html.escape(s, quote=True)

def _fr(o):  # tipografía francesa en todos los textos
    if isinstance(o, str): return frtypo(o)
    if isinstance(o, (list, tuple)): return type(o)(_fr(x) for x in o)
    if isinstance(o, dict): return {k: _fr(v) for k, v in o.items()}
    return o
UI["fr"] = _fr(UI["fr"]); FLOW_TR["fr"] = _fr(FLOW_TR["fr"]); PAGES_TR["fr"] = _fr(PAGES_TR["fr"])

def assets(lang):
    """Prefijo hasta la raíz de la web desde una página de segundo nivel (/slug/ o /en/slug/)."""
    return "../" if lang == "es" else "../../"

def lang_switch(key, cur):
    links = "".join(f'<a href="{path_of(key, l)}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == cur else '') + f'>{l.upper()}</a>' for l in LANGS)
    return f'<div class="lang" role="navigation" aria-label="{UI[cur]["lang_aria"]}">{links}</div>'

def hreflang_links(key):
    out = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{path_of(key, l)[1:]}">' for l in LANGS)
    return out + f'<link rel="alternate" hreflang="x-default" href="{BASE}{path_of(key, "es")[1:]}">'

def nav(lang="es", key=""):
    u, A = UI[lang], assets(lang)
    links = "".join(f'<a href="../#{a}">{e(t)}</a>' for a, t in zip(("servicios", "soluciones", "proceso", "preguntas"), u["nav"]))
    return f'''<a class="skip" href="#main">{e(u["skip"])}</a>
<header class="nav"><div class="wrap nav__in">
  <a class="brand" href="../" aria-label="{e(u["home_aria"])}"><img src="{A}logo/ecuestudio-logo-oscuro.svg" alt="EcueStudio" width="118" height="28"></a>
  <nav class="nav__links" aria-label="{e(u["main_aria"])}">{links}</nav>
  {lang_switch(key, lang)}
  <a class="btn btn--main" href="../#contacto">{e(u["cta"])}</a>
</div></header>'''

def footer(lang="es"):
    u, A = UI[lang], assets(lang)
    links = "".join(f'<li><a href="../{slug_of(p["slug"], lang)}/">{e(local(p, lang)["nav"])}</a></li>' for p in PAGES)
    h1, h2, h3 = (e(x) for x in u["foot_h"])
    m, x, q = (e(x) for x in u["foot_co"])
    return f'''<footer class="foot"><div class="wrap">
  <div class="foot__cols">
    <div><a class="brand" href="../"><img src="{A}logo/ecuestudio-logo-oscuro.svg" alt="EcueStudio" width="118" height="28"></a><p>{e(u["foot_p"])}</p></div>
    <div><h4>{h1}</h4><ul>{links}</ul></div>
    <div><h4>{h2}</h4><ul><li><a href="../#proceso">{m}</a></li><li><a href="../#ejemplos">{x}</a></li><li><a href="../#preguntas">{q}</a></li></ul></div>
    <div><h4>{h3}</h4><ul><li><a href="../#contacto">{e(u["foot_meet"])}</a></li><li><a href="mailto:info@ecuestudio.com">info@ecuestudio.com</a></li><li><a href="tel:+34683394458">{e(u["phone"])}</a></li><li><a href="https://www.tiktok.com/@ecuestudio.com" rel="noopener" target="_blank">TikTok</a></li></ul></div>
  </div>
  <div class="foot__row"><span>© 2026 EcueStudio</span><span>{e(u["brands"])} · <a href="../{slug_of("aviso-legal", lang)}/">{e(u["legal"])}</a></span></div>
</div></footer>'''

def local(p, lang):
    """La página p (castellano) con los textos del idioma pedido."""
    if lang == "es": return p
    t = dict(PAGES_TR[lang][p["slug"]])
    if t["visual"] != "flow":
        src = p["visual"][0]
        t["visual"] = (src.replace("../img/", f"../../img/{lang}/"),) + tuple(t["visual"])
    return t

def flow(lang):
    if lang == "es": return FLOW
    f = FLOW_TR[lang]
    before = "".join(f'<li class="x">{e(s)}</li>' if i in (2, 3, 4, 6) else f'<li>{e(s)}</li>' for i, s in enumerate(f["b"]))
    after = "".join(f"<li>{e(s)}</li>" for s in f["a"])
    return f'''<div class="frame"><div class="flow" role="img" aria-label="{e(f["aria"])}">
<div><h3>{e(f["before"])}</h3><ol>{before}</ol></div>
<div class="after"><h3>{e(f["after"])}</h3><ol>{after}</ol></div>
</div><figcaption>{e(f["cap"])}</figcaption></div>'''

def page(p, lang="es"):
    key, u, A, t = p["slug"], UI[lang], assets(lang), local(p, lang)
    url = BASE + path_of(key, lang)[1:]
    if t["visual"] == "flow":
        vis = flow(lang); img = BASE + "og.png"
    else:
        src, alt, cap = t["visual"]
        w, h = DIMS[os.path.basename(src)]
        vis = f'<figure class="frame" style="margin:0"><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" fetchpriority="high"><figcaption>{e(cap)}</figcaption></figure>'
        img = BASE + src.replace(A, "")
    signs = "".join(f"<li>{e(s)}</li>" for s in t["signs"])
    feats = "".join(f'<div class="feat"><i>{ICON}</i><h3>{e(a)}</h3><p>{e(d)}</p></div>' for a, d in t["feats"])
    ct, gen, us, note = t["cmp"]
    cmp = (f'<div><h3>{e(u["gen"])}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in gen)}</ul></div>'
           f'<div class="us"><h3>{e(u["us"])}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in us)}</ul></div>')
    steps = "".join(f"<div><h3>{e(a)}</h3><p>{e(d)}</p></div>" for a, d in u["steps"])
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faqs"])
    more = "".join(f'<a href="../{slug_of(o["slug"], lang)}/"><b>{e(local(o, lang)["nav"])}</b><span>{e(local(o, lang)["eyebrow"])}</span></a>' for o in PAGES if o is not p)
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "serviceType": t["nav"], "description": t["desc"], "url": url,
         "availableLanguage": lang,
         "provider": {"@type": "ProfessionalService", "name": "EcueStudio", "url": BASE, "logo": BASE + "logo/ecuestudio-icono.svg"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": u["home"], "item": BASE + path_of("", lang)[1:]},
            {"@type": "ListItem", "position": 2, "name": t["nav"], "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]]},
    ]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">
{hreflang_links(key)}
<meta property="og:type" content="website"><meta property="og:locale" content="{OG_LOCALE[lang]}"><meta property="og:site_name" content="EcueStudio">
<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b1612">
<link rel="icon" href="{A}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{A}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}css/paginas.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{nav(lang, key)}
<main id="main">
  <div class="wrap">
    <nav class="crumbs" aria-label="{e(u["crumbs_aria"])}"><ol><li><a href="../">{e(u["home"])}</a></li><li aria-current="page">{e(t["nav"])}</li></ol></nav>
    <section class="hero">
      <div><span class="eyebrow">{e(t["eyebrow"])}</span><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p>
        <div class="ctas"><a class="btn btn--main" href="../#contacto">{e(u["cta"])} {ARROW}</a><a class="btn btn--ghost" href="../#sistema">{e(u["see_real"])}</a></div></div>
      {vis}
    </section>
  </div>
  <section class="s"><div class="wrap">
    <div class="s__head"><h2>{e(u["signs_h"])}</h2><p>{e(u["signs_p"])}</p></div>
    <ul class="signs">{signs}</ul>
  </div></section>
  <section class="s"><div class="wrap">
    <div class="s__head"><h2>{e(u["feats_h"])}</h2><p>{e(u["feats_p"])}</p></div>
    <div class="grid3">{feats}</div>
  </div></section>
  <section class="s"><div class="wrap">
    <div class="s__head"><h2>{e(ct)}</h2><p>{e(u["cmp_p"])}</p></div>
    <div class="cmp">{cmp}</div>
    <p class="note">{e(note)}</p>
  </div></section>
  <section class="s"><div class="wrap">
    <div class="s__head"><h2>{e(u["steps_h"])}</h2><p>{e(u["steps_p"])}</p></div>
    <div class="steps">{steps}</div>
  </div></section>
  <section class="s"><div class="wrap faq">
    <h2>{e(u["faq_h"])}</h2>
    <div>{faqs}</div>
  </div></section>
  <section class="cta"><div class="wrap">
    <h2>{e(u["cta_h"])}</h2>
    <p>{e(u["cta_p"])}</p>
    <div class="ctas"><a class="btn btn--main" href="../#contacto">{e(u["cta"])} {ARROW}</a></div>
  </div></section>
  <section class="s"><div class="wrap">
    <div class="s__head"><h2>{e(u["more_h"])}</h2><p>{e(u["more_p"])}</p></div>
    <div class="more">{more}</div>
  </div></section>
</main>
{footer(lang)}
<script src="{A}avisos.js" defer></script>
</body>
</html>
'''

def sitemap():
    keys = [""] + [p["slug"] for p in PAGES]  # el aviso legal no se indexa (noindex)
    def alts(k): return "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{path_of(k, l)[1:]}"/>' for l in LANGS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{path_of(k, "es")[1:]}"/>'
    rows = "".join(f"  <url><loc>{BASE}{path_of(k, l)[1:]}</loc><lastmod>{HOY}</lastmod>{alts(k)}</url>\n" for k in keys for l in LANGS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + rows + "</urlset>\n")

if __name__ == "__main__":
    missing = [(l, p["slug"]) for l in LANGS[1:] for p in PAGES if p["slug"] not in PAGES_TR[l]]
    if missing: sys.exit(f"Faltan traducciones en generador/paginas_i18n.py: {missing}")
    for lang in LANGS:
        for p in PAGES:
            d = os.path.join(ROOT, *([] if lang == "es" else [lang]), slug_of(p["slug"], lang)); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(p, lang))
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sitemap())
    open(os.path.join(ROOT, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\nDisallow: /generador/\nDisallow: /version-\n\nSitemap: " + BASE + "sitemap.xml\n")
    print("ok", len(PAGES), "páginas ×", len(LANGS), "idiomas")
