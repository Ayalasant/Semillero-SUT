## Para qué sirve esta guía

Esta guía propone las preguntas para analizar el perfil de las 48 personas encuestadas en La Aurora (corte del 26 de noviembre de 2026). Se trabaja junto al notebook **Perfil_encuestados_La_Aurora.ipynb**, que carga el Excel, verifica y limpia los datos y produce los gráficos base.

**Cómo trabajarla**

1.  Ejecuten el notebook completo y revisen cada gráfico antes de abrir las preguntas.
2.  Respondan cada pregunta **con datos**: una tabla, un gráfico o un cálculo agregado al notebook, más dos o tres frases de interpretación.
3.  Anoten las decisiones que tomen (agrupar categorías, descartar casos). Otra persona debe poder repetir su análisis.

**Reglas de juego para leer estos datos**

- Con 48 encuestas, **una persona equivale a unos 2 puntos porcentuales**. Una diferencia de 5 puntos entre grupos puede ser una o dos personas.
- La muestra no es aleatoria: se tomó por intercepción, en sábados y de día. Describe a quienes encontramos, no a todo el barrio.
- Un hallazgo con pocos casos es una **hipótesis** para la siguiente fase, no una conclusión.
- Las funciones `barras()` y `conteo()` del notebook sirven para cualquier variable. Para cruzar dos variables usen `pd.crosstab(d["var1"], d["var2"])`.

## 1. Calidad del dato

La sección 2 del notebook ya detecta varios problemas: una fecha mal digitada (encuesta 45), una encuesta sin atributos (13), respuestas “NS/NA” y ocupaciones escritas a mano. Estas preguntas buscan que el grupo entienda y discuta esas decisiones.

1.  ¿Qué errores de digitalización podrían existir que las revisiones del notebook **no** detectan? Piensen en una edad mal escrita que sigue siendo un número válido o en una respuesta marcada en la opción de al lado.
2.  Revisen las recodificaciones de la sección 3 (“Recuperador/a”, “Publicista”, “Rodilla”). ¿Están de acuerdo? Si cambian alguna, ¿qué cambia en los resultados?
3.  ¿Qué diferencia hay, para el análisis, entre “NS/NA” y una celda vacía? ¿Deberíamos registrarlas distinto?
4.  ¿Cómo debería registrarse en campo una respuesta que no está entre las opciones? ¿Conviene agregar “Otra, ¿cuál?” al formulario?

## 2. Quiénes son

Gráficos de la sección 5.1 del notebook: edad, estrato, ocupación, vehículos y limitaciones. La muestra tiene 56 % de mujeres, una edad mediana de 56 años y 65 % de hogares sin vehículo.

1.  **¿A quién estamos escuchando?** ¿Qué grupos quedan sub o sobrerrepresentados por encuestar en sábado y de día (personas jóvenes, quienes trabajan entre semana, quienes caminan de noche)? ¿Cómo lo comprobarían?
2.  Comparen la distribución por edad, género y estrato con datos de población del sector (Censo 2018 del DANE o Encuesta de Calidad de Vida de Medellín). ¿Se parece la muestra a la población de La Aurora?
3.  Los hombres encuestados son mayores que las mujeres (mediana de 66 frente a 52 años). ¿Qué podría explicarlo: quién está en la calle a esa hora o a quién se acerca cada encuestador/a?
4.  ¿Qué significa para la movilidad del barrio que dos de cada tres hogares no tengan vehículo y que la moto sea casi el único que aparece?
5.  Una de cada cinco personas reporta alguna limitación para caminar, ver u oír. ¿En qué se diferencian sus recorridos de los del resto (duración, frecuencia, compañía)?

## 3. Cómo es su recorrido

Gráficos de la sección 5.2 del notebook: motivo, frecuencia, duración, otro medio, compañía y razón para caminar. La mitad camina el trayecto casi a diario, con una duración mediana de unos 15 minutos.

1.  **¿Caminata elegida o caminata cautiva?** Agrupen las razones de la pregunta 7.01 en “por elección” (gusto, salud) y “por necesidad” (no hay otra opción, ahorro, cercanía). ¿Qué proporción camina por necesidad? ¿Cambia según estrato, vehículos del hogar o edad?
2.  Cerca de la mitad combina la caminata con Metrocable, bus o moto. ¿Esos recorridos a pie son más largos o más cortos que los que se hacen todo a pie? Comparen `minutos` entre ambos grupos.
3.  ¿Hay diferencias de género en el **motivo** y la **compañía** (ir con niños, con carga, acompañar a otra persona)? ¿Qué nos dice eso sobre la movilidad del cuidado?
4.  ¿Cómo interpretan una duración de unos 15 minutos frente a la escala del barrio y la ubicación de la estación del Metrocable? Usen el origen y el destino (1.01 y 1.02) para ubicar algunos recorridos en un mapa.
5.  El motivo más frecuente es el trabajo. ¿Trabajan dentro de La Aurora o salen del barrio? ¿Qué nos dicen los destinos?

## 4. Qué valoran

Gráfico de la sección 5.3 del notebook (pregunta 6.11). La seguridad frente a robos (I6) es el atributo más elegido como el más importante, seguido de limpieza y entorno (I10).

1.  ¿Coincide lo más valorado con cómo calificaron su recorrido? Para la seguridad, comparen I6 con A13. ¿Qué lectura hacen si un atributo es importante y está bien evaluado, frente a importante y mal evaluado?
2.  **Análisis importancia–desempeño.** Para cada atributo calculen la importancia promedio (I1–I10) y la evaluación promedio de los ítems A que le corresponden (tabla abajo). Ubíquenlos en un plano con importancia en un eje y desempeño en el otro, dividido por los promedios. ¿Qué atributos caen en “muy importante y mal evaluado”? Esos serían las prioridades de intervención.
3.  ¿Valoran lo mismo las personas mayores o con limitaciones que el resto? Miren en particular las pendientes (I2 y A3) y los andenes (I1 y A1, A2).
4.  Las mujeres y los hombres, ¿priorizan atributos distintos?

**Correspondencia entre importancia (I) y evaluación (A)**

| **Importancia**                        | **Ítems de evaluación** |
|----------------------------------------|-------------------------|
| I1 Andenes continuos y anchos          | A1, A2                  |
| I2 Pendientes suaves                   | A3                      |
| I3 Ir directo, sin rodeos              | A4, A5                  |
| I4 Cruces seguros                      | A9, A10                 |
| I5 Andenes libres de motos y ventas    | A11, A12                |
| I6 Seguridad frente a robos            | A13                     |
| I7 Sombra y árboles                    | A6                      |
| I8 Comercio y actividades              | A7                      |
| I9 Presencia de otras personas         | A8                      |
| I10 Limpieza, ruido, entorno agradable | A14, A15, A16           |

La correspondencia es una propuesta. Si el grupo cree que algún ítem A encaja mejor en otro atributo, que lo justifique.

## 5. Trabajo de campo

Gráficos de la sección 5.4 del notebook: encuestas por jornada (37 el 17 de octubre y 11 el 24) y por encuestador/a. Ya se ve un posible sesgo: algunas personas encuestaron casi solo mujeres y otras casi solo hombres.

1.  ¿Hay un **efecto encuestador**? Comparen, por persona que encuesta, el género y la edad de quienes respondieron y la calificación promedio de la experiencia (E1–E6). ¿Algunos estudiantes tienden a abordar a cierto tipo de personas?
2.  ¿Cambian las respuestas según la jornada o el clima del momento (soleado, nublado, lloviendo)?
3.  Revisen las observaciones de quien encuesta en el Excel. ¿Qué situaciones afectaron la calidad de las respuestas y cómo se podrían prevenir?
4.  Con lo aprendido, ¿cómo planearían la siguiente jornada para equilibrar la muestra? Piensen en horarios, días de semana, puntos de intercepción y cuotas por edad y género.

## 6. Para ir más allá

El perfil es la puerta de entrada. La encuesta también tiene la escala de experiencia (E1–E7), la evaluación del entorno (A1–A16) y la importancia de atributos (I1–I10). En el notebook, `experiencia` es el promedio de E1–E6 (1 = muy mala, 5 = muy buena).

| **Pregunta de investigación**                                    | **Variables**                                       | **Pista técnica**                                          |
|------------------------------------------------------------------|-----------------------------------------------------|------------------------------------------------------------|
| ¿Quiénes viven una peor experiencia al caminar?                  | `experiencia` por género, edad, estrato, limitación | `d.groupby(...)["experiencia"].mean()` y diagramas de caja |
| ¿Qué atributos del entorno se asocian con una mejor experiencia? | `experiencia` frente a A1–A16                       | correlación de Spearman: `.corr("spearman")`               |
| ¿Quiénes volverían a hacer el recorrido a pie?                   | E7 por razón para caminar (7.01)                    | `pd.crosstab`                                              |
| ¿Coincide la percepción con la forma de la red?                  | origen y destino (1.01–1.02), A4 y A5               | contrastar con los índices de conectividad del Compendio   |

**Preguntas de cierre para discutir en grupo**

1.  Con 48 encuestas, ¿qué conclusiones podemos afirmar con confianza y cuáles son solo hipótesis? Calculen un intervalo de confianza aproximado para un porcentaje clave, por ejemplo “hogares sin vehículo”.
2.  ¿Qué preguntas del formulario funcionaron mal en campo (respuestas ambiguas, “No sabe”, texto libre) y cómo las mejorarían?
3.  Si tuvieran que contarle a la comunidad de La Aurora **un solo hallazgo** sobre quiénes caminan el barrio, ¿cuál sería y con qué gráfico lo mostrarían?

**Entregable sugerido**

Una copia del notebook con sus análisis agregados al final, y una presentación de 10 minutos con tres hallazgos, cada uno con su gráfico, el número de casos que lo sostiene y la pregunta que deja abierta para la siguiente fase.
