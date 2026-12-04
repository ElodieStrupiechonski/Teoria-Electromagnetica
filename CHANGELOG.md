# Historial de versiones

La numeración sigue las etiquetas (*tags*) de GitHub, que son las versiones archivadas en Zenodo. Cada versión archivada tiene su propio DOI de versión; el DOI de concepto [10.5281/zenodo.23423156](https://doi.org/10.5281/zenodo.23423156) (citar «todas las versiones») resuelve siempre a la más reciente.

## Rama principal después de la v1.4 (20 nov)

- Libro de bolsillo (4 dic): PDF digital y de impresión reemplazados, con el Anexo E reescrito (cinco fenómenos de la naturaleza y de la ingeniería, con figuras y referencias con DOI) y los términos de glosario ajustados. Se añade `Libro_TEM_cuadernillo.pdf` (30 páginas, carta horizontal, para armar cuadernillo) con su tarjeta en la portada. Los tres archivos corresponden al borrador de Zenodo 10.5281/zenodo.24792866.
- Página nueva `Autoevaluacion_U4.html` (repaso de la Unidad 4, 25 nov): 17 problemas con datos nuevos cada vez en los cinco tipos del examen final, comprobación con 2 % de tolerancia (0.2 dB en decibeles; lectura gráfica en los de carta de Smith), solución paso a paso con los números del problema y construcción en la carta de Smith. El avance se guarda solo en el navegador.
- Explorador nuevo `FEM_explorador.html` (4.10–4.11 · P16, 25 nov): método del elemento finito resuelto en el navegador con triángulos lineales. Malla ajustable de la guía rectangular o de doble cresta, matrices de rigidez y de masa del triángulo seleccionado, frecuencias de corte de los cuatro primeros modos TE frente a la fórmula exacta con el error estimado (π²/6)(h/λ_t)², estudio de convergencia, mapas del campo eléctrico transversal y de H_z, caso de una dimensión con sus matrices ensambladas y tres ejercicios. Veinticuatro exploradores.
- Explorador nuevo `OndaQueRebota_explorador.html` (4.10): modelo de la onda que rebota entre dos paredes conductoras. Campo animado y sus dos ondas planas componentes, rayos con el ángulo θ, reglas de λ₀ y λ_g, régimen bajo el corte con 1/α, carrera entre la fase, una señal en el vacío y la energía, curva de v_p y v_g contra f/f_c, sección «¿Puede la velocidad de fase ser mayor que c?» con un pulso de banda angosta y la cresta marcada, y tres ejercicios con pista al tercer intento. Veintitrés exploradores.

## [1.4] · 2026-11-09 · DOI de versión: se anota al publicar la *release* v1.4 en Zenodo

Veintidós exploradores. Reúne los cambios de la rama principal posteriores a la v1.3.1 (21 oct a 6 nov), detallados abajo.

### Unidad 4 completa y tarjetas de práctica (6 nov)
- Explorador nuevo `ImpedanciaEntrada_explorador.html` (4.5–4.6 · P14): líneas cortas como reactancias. R y X de entrada contra ℓ/λ en corto, abierto o con carga; inductancia o capacitancia equivalente y comparación con L′ℓ y C′ℓ; medición de Z₀ = √(Z_sc Z_oc) y de v_p con un medidor LCR; pérdidas (R′ ∝ √f, G′ ∝ f) y condición de Heaviside con α(f) y v_p(f); paso a paso y tarjeta para la P14 con fragmento en Python.
- Explorador nuevo `Acoplamiento_explorador.html` (4.8–4.9 · P15): transformador λ/4 (en la carga real o en V_máx/V_mín) y stub en corto en paralelo con sus dos soluciones; recorrido numerado en la carta de Smith; ancho de banda |Γ(f)| de cada diseño (S ≤ 2); paso a paso para Z_L = 100 + j50 Ω y práctica con comprobación.
- Carta de Smith: admitancias (y = −Γ, rejilla g–b), V_máx y V_mín con d_máx/λ, escala exterior de longitudes de onda hacia el generador, modo práctica con retroalimentación y paso a paso.
- Guía de onda: relleno dieléctrico ε_r, tabla de los ocho primeros modos TE/TM con Z_TE, Z_TM y atenuación bajo el corte, diagrama de dispersión con v_p y v_g, patrones de campo transversal de TE₁₀, TE₂₀, TE₀₁, TE₁₁ y TM₁₁, paso a paso de la frecuencia de corte y tarjeta para la P16.
- Tarjetas «Para la práctica»: P10 en Snell (figura del semicilindro, tabla de predicciones, ajuste por mínimos cuadrados), P11 en Fresnel (θ_B y θ_c en acrílico y agua, figura con analizador, tabla de registro); Fresnel añade acrílico (PMMA, n = 1.49) y agua con n = 1.333.
- Línea de transmisión: potencia incidente, reflejada y en la carga, pérdida de retorno y pérdida por desacoplamiento.
- Portada, menú lateral, README, sitemap y `.zenodo.json`: 22 exploradores.

### Estilo académico y navegación lateral (6 nov)
- Tipografía institucional del Manual de identidad gráfica de la ENES Juriquilla (nov. 2025): Century Gothic en títulos (respaldo web Questrial), Arial/Helvética en texto, controles y lecturas con cifras tabulares, Cambria en fórmulas (respaldo STIX Two Text). Se retiran Spectral e IBM Plex. Script `add_tipografia_em.py` (idempotente).
- Notación: los subíndices y superíndices escritos a mano (Z_L, Z_in, v_p, V_inc, e^(−z/δ)) y los subíndices Unicode (Z₀, η₁, TE₁₀) se muestran como subíndices y superíndices reales en el texto, en las lecturas que generan los scripts y en los lienzos (canvas). Script `estilo_academico_em.py` (idempotente).
- Puntuación académica: la raya (U+2014) se sustituye por dos puntos, comas o punto medio en todo el sitio y en los scripts de mantenimiento; los intervalos conservan la semirraya (3.6–3.8). Los valores aún no calculados se muestran con «…».
- Navegación: el menú superior pasa a un panel lateral fijo a la izquierda con anterior/siguiente (nombre del explorador vecino), buscador (tecla /), lista por unidades con la página actual marcada y atajos ← →; en pantallas de menos de 1100 px se abre con «☰ Temario» y se cierra con ✕, Esc o tocando fuera.
- Línea de transmisión: la etiqueta del plano de medición ya no se corta en el borde del lienzo.

### Rama principal después de la v1.3.1 (21 a 29 oct)
- Documentación del expediente de auditoría según el informe de cierre: origen de los informes declarado (asistente de IA), informes de verificación y cierre añadidos, fecha de `CITATION.cff`.
- Efecto piel: profundidades mayores que 10⁴ km en notación científica.
- Portada con `<head>`/`<body>` explícitos (requisito del verificador de Google Search Console).
- `.zenodo.json`: el sitio web como trabajo relacionado (*isSupplementedBy*), para las versiones futuras.
- Fresnel (adelanta puntos de la 1.4): diagrama de rayos con potencia por polarización, escuadra de 90° en Brewster y rayo rasante en el crítico; botón «⇄ Invertir el sentido»; T⊥ y T∥, fase de Γ y penetración 1/α en reflexión total; tabla «Brewster o crítico» y práctica con retroalimentación; etiquetas `<label for>` en sus entradas. Paneles de campo evanescente (perfil e^(−αz), λ₀ en nm, sensado ATR) y de fibra óptica con una fibra vecina (reflexión total frustrada, fórmula de Zhu *et al.* 1986 verificada contra matriz de transferencia). Convención de color unificada: azul = ∥, rojo = ⊥; el ángulo crítico pasa a granate.
- Explorador nuevo `TDR_explorador.html` (3.2 · P8): escalón en cable coaxial de 50 Ω con carga variable (corto … abierto, 22/50/100 Ω), longitud L y factor de velocidad; esquema eléctrico con convenciones (fuente con R_s, línea, carga, voltímetro); pantalla de osciloscopio simulada con el punto de medida en la T (montaje A) o sobre la carga (montaje C); onda V⁺, V⁻ y total a lo largo del cable con animación; guía para llenar la Tabla A de la práctica en los dos montajes; práctica de lectura de Γ y Z_L. Portada: 20 exploradores.
- Reparto Snell/Fresnel sin duplicar: Snell (3.5) se queda con la geometría (refracción, ángulo crítico, fibra óptica con rebotes, apertura numérica y fibra vecina por reflexión total frustrada (la luz acoplada queda guiada también en la segunda fibra)); Fresnel (3.6–3.8) con amplitudes y polarización (coeficientes, Brewster, campo evanescente, ATR). El ángulo de Brewster sale del título y del formulario de Snell; cada página enlaza a la otra. Portada actualizada.

## [1.3.1] · 2026-10-21 · DOI de versión [10.5281/zenodo.23538848](https://doi.org/10.5281/zenodo.23538848)

Atiende el informe de verificación de la v1.3 (detalle en [`auditoria/RESPUESTA_AUDITORIA.md`](auditoria/RESPUESTA_AUDITORIA.md), sección 6).

### Corregido
- Efecto piel: forma numéricamente estable de α (antes «δ = Infinity» con σ muy pequeña); validación de σ y εᵣ; longitudes en km.
- Espectro: fronteras 750 nm y 380 nm calculadas exactamente.
- Fresnel: teflón con su índice óptico (1.35).
- CapaDielectrica: bloque «Cómo citar»; nombre accesible en los lienzos que faltaban (CapaDielectrica, Anatomía, Espectro).
- Metadatos: `.zenodo.json` presente en la raíz (tipo «lección»), sin número de versión fijo; páginas con «Versión 1.3.1» y el DOI de concepto.
- Matriz de respuesta: la auditoría se hizo sobre el commit `92f6190`, no sobre la v1.2.

### Añadido
- Datos para buscadores en las 20 páginas (título descriptivo, descripción, URL canónica, Open Graph, schema.org *LearningResource*), `sitemap.xml` y verificación de Google Search Console; script `add_seo_em.py`.
- Carpeta `auditoria/` con los informes de auditoría, verificación y cierre (elaborados con Claude, asistente de IA de Anthropic, a petición de la autoría; ver `auditoria/README.md`) y la matriz de respuesta.

## [1.3] · 2026-10-19 · DOI de versión [10.5281/zenodo.23482923](https://doi.org/10.5281/zenodo.23482923)

Versión que atiende la auditoría del sitio asistida por IA (19 de octubre de 2026). El detalle hallazgo por hallazgo, con la decisión tomada y la verificación, está en [`auditoria/RESPUESTA_AUDITORIA.md`](auditoria/RESPUESTA_AUDITORIA.md).

### Añadido
- Seis exploradores nuevos: Ley de Gauss, Capacitor con dieléctrico, Inducción de Faraday (Unidad 1); Línea de transmisión, Carta de Smith y Guía de onda rectangular (Unidad 4). La colección pasa de 13 a 19 exploradores.
- Entradas numéricas directas, formulario plegable y código de color (constantes de la naturaleza / variables) en todas las fichas.
- Hipótesis de cada modelo declaradas en pantalla.
- Scripts de mantenimiento `add_doctype_em.py` (estructura para teléfono) y `set_version_em.py` (versión única en todo el sitio).

### Corregido
- Estructura HTML: doctype, `lang="es"` y `meta viewport` en las 20 páginas; el sitio se lee correctamente en pantalla de teléfono (390 px).
- Doppler: fórmula relativista para ondas electromagnéticas (antes, aproximación acústica).
- Efecto piel: α y β generales en todo régimen; fase de H (retrasada); umbrales de régimen.
- Espectro: frontera infrarrojo/visible en 750 nm.
- Inducción: el flujo mostrado es Φ (no NΦ); desfase y sentido de Lenz.
- RC (corchete Δt), Polarización (clasificación circular por relación axial), Microondas (frecuencia mínima), Guía de onda (conteo de modos TE/TM), Anatomía de una gráfica (código generado).
- Metadatos: README y `CITATION.cff` coherentes con el contenido; versión única citada en las páginas del repositorio. (`.zenodo.json` no llegó a subirse en esta versión: Zenodo la archivó como «software»; corregido en 1.3.1.)

> Nota: la copia archivada en Zenodo de la v1.3 rotula sus páginas con el número «1.2», porque la etiqueta v1.2 ya estaba ocupada por el depósito anterior y la etiqueta se cambió al publicar. El contenido es el descrito aquí; la rotulación se unificó a «1.3» en el repositorio inmediatamente después.

## [1.2] · 2026-10-16 · DOI de versión [10.5281/zenodo.23423157](https://doi.org/10.5281/zenodo.23423157)
- Primer depósito en Zenodo (páginas rotuladas internamente con el número «1.1»). Barra de navegación por temario, contador de visitas, portada ordenada por unidades, 13 exploradores. La auditoría se hizo sobre un commit posterior (`92f6190`, 19 de octubre), no depositado.

## [1.0]–[1.1] · septiembre–octubre de 2026 (sin depósito en Zenodo)
- Primera publicación en GitHub Pages: 9 exploradores; después, navegación y contador.
