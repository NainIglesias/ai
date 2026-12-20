# Aprendizaje supervisado

Aprender a partir de ejemplos etiquetados: regresión y clasificación con los algoritmos clásicos, y cómo saber si un modelo funcionará con datos que no ha visto. Aquí la evaluación no es un paso final; se enseña junto a los modelos desde el principio.

Los notebooks se agrupan por lo que enseñan: `algorithms/` (cómo aprende cada modelo), `ml-fundamentals/` (lo que comparten todos los modelos: ajustar, juzgar, controlar la complejidad), `evaluation/` (métricas y errores) y `basic-workflows/` (ejemplos pequeños de principio a fin). El itinerario recorre las carpetas en el orden en que se necesitan las ideas: síguelo a él y no a las carpetas.

## Itinerario

### Parte 1 · Regresión, de principio a fin

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | ★ básico | [Regresión lineal](algorithms/linear-models/linear_regression.ipynb) | Un primer modelo: ajustar una recta minimizando un error, predicción, regresión múltiple |
| 2 | ★ básico | [Árboles de decisión](algorithms/tree-based/decision_trees.ipynb) | Árboles para clasificación y regresión; un modelo lo bastante flexible para ajustarse demasiado bien a sus datos de entrenamiento |
| 3 | ★ básico | [El sobreajuste y la división en entrenamiento y prueba](ml-fundamentals/overfitting_and_the_split.ipynb) | Por qué un modelo debe juzgarse con datos que no vio; subajuste y sobreajuste; divisiones aleatorias y estratificadas; el conjunto de prueba representa los datos que el modelo encontrará en producción |
| 4 | ★ básico | [Viviendas de California, paso a paso](basic-workflows/california_by_hand.ipynb) | Un primer flujo de trabajo completo, con cada paso escrito a mano: dividir, escalar, entrenar, predecir, evaluar; estimadores, transformadores y predictores |
| | proyecto | [Valoración de viviendas](https://github.com/avidaldo/idealista18-avm), el proyecto de SAA | Haz fork, construye su tabla con un solo comando (su README explica cómo), lee su exploración de los anuncios y continúa su notebook *A first model* con un flujo de trabajo como el del notebook 4: una regresión lineal y después un árbol de decisión. A partir de aquí, el grupo lo mejora paso a paso a lo largo del curso: su [plan de trabajo](https://github.com/avidaldo/idealista18-avm/blob/main/WORK_PLAN.md) da la semana de cada paso, y el foro anuncia cada paso |
| 5 | ★ básico | [Bosques aleatorios](algorithms/tree-based/random_forests.ipynb) | Ensembles: promediar muchos árboles que ven cada uno datos distintos |
| 6 | ★ básico | [Gradient boosting](algorithms/tree-based/gradient_boosting.ipynb) | Árboles añadidos de uno en uno, cada uno corrigiendo los errores de los anteriores; tasa de aprendizaje y número de árboles; por qué es el primer modelo fuerte habitual con una tabla |
| 7 | ★ básico | [XGBoost](algorithms/tree-based/xgboost.ipynb) | La biblioteca que usan la mayoría de los equipos para el gradient boosting: un objetivo regularizado, valores ausentes tratados de forma nativa, parada temprana con un conjunto de validación; LightGBM y CatBoost |
| 8 | ★ básico | [Medir el error de un modelo de regresión](evaluation/regression_metrics.ipynb) | MAE, RMSE, R², errores porcentuales (MAPE) y la proporción de predicciones dentro del 10 %; una referencia (*baseline*) con la que comparar; qué medida responde a qué pregunta |
| | ★ básico | [Dividir por tiempo](https://github.com/avidaldo/king-county/blob/master/03-temporal_leakage.ipynb), en el ejemplo resuelto de King County | Con ventas de casas que abarcan año y medio, una división aleatoria deja que el modelo aprenda de ventas posteriores a aquellas con las que se prueba; dividir por fecha mide lo que hará de verdad |
| | apoyo | [Ventas de casas en King County](https://github.com/avidaldo/king-county), sus otros notebooks | Explorar los datos, la misma casa vendida más de una vez, el preprocesamiento paso a paso y como pipeline, modelos comparados y ajustados, y una red neuronal frente al mejor de ellos |

### Parte 2 · Vecinos y errores

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 9 | ★ básico | [k vecinos más cercanos](algorithms/neighbours/knn.ipynb) | Un modelo que guarda ejemplos en lugar de aprender parámetros, y predice a partir de los más parecidos; por qué importa el escalado; elegir *k* |
| | profundización | [El error de entrenamiento de k-NN](algorithms/neighbours/complementary/knn_training_error.ipynb) | Por qué el propio objetivo de cada fila de entrenamiento reduce el error de entrenamiento de k-NN; dejar la fila fuera de sus propios vecinos mide el modelo con honestidad y elige *k* sin el conjunto de prueba; validación cruzada dejando uno fuera |
| | profundización | [Pesos uniformes y por distancia](algorithms/neighbours/complementary/knn_weights.ipynb) | Cómo cambia la frontera de decisión al ponderar los vecinos por su distancia, y por qué eso deja sin sentido la exactitud de entrenamiento |
| 10 | ★ básico | [Análisis de errores: dónde falla un modelo](evaluation/error_analysis.ipynb) | Mirar los errores en lugar de su media: por grupo, en un mapa, a lo largo del tiempo, en cada dirección; convertir lo que encuentres en la siguiente variable o el siguiente modelo |

### Parte 3 · Elegir un modelo con honestidad

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 11 | ★ básico | [Validación y selección de modelos](ml-fundamentals/validation_and_model_selection.ipynb) | Por qué elegir con el conjunto de prueba es una fuga; una división en tres partes; comparar modelos con el conjunto de validación y probar una sola vez |
| 12 | ★ básico | [Viviendas de California con pipelines](basic-workflows/california_with_pipelines.ipynb) | El flujo de trabajo del 4 con los datos en bruto, como un pipeline: `Pipeline`, `ColumnTransformer`, `FunctionTransformer`; preprocesamiento ajustado solo con los datos de entrenamiento; cuatro modelos comparados con un conjunto de validación |
| | apoyo | [Viviendas de California, de principio a fin](https://github.com/avidaldo/california_e2e), un ejemplo resuelto | Un proyecto completo con los distritos de los notebooks 4 y 12, desde plantear el problema hasta un modelo ajustado. Su carpeta `notes/` vuelve a explicar cada paso, así que puede leerse por sí sola |
| 13 | estándar | [Controlar la complejidad: regularización](ml-fundamentals/regularization.ipynb) | La profundidad de un árbol, *k* y una penalización como el mismo tipo de ajuste; Ridge (L2) y Lasso (L1) frente a una curva sobreajustada |
| 14 | ★ básico | [Validación cruzada y búsqueda de hiperparámetros](ml-fundamentals/cross_validation_and_search.ipynb) | Validación cruzada k-fold y ordenada en el tiempo; búsqueda en rejilla y aleatoria; por qué la prueba final se sigue haciendo una sola vez |
| | apoyo | [Progresión de la diabetes](basic-workflows/complementary/diabetes_progression.ipynb) | Un flujo de trabajo de regresión con los datos de diabetes de scikit-learn: lo que dice la documentación sobre variables que llegan ya escaladas |
| 15 | ★ básico | [Fuga de datos](ml-fundamentals/data_leakage.ipynb) | Cuatro demostraciones breves de una puntuación mejor por una evaluación peor: preprocesar antes de dividir, una variable que contiene el objetivo, el mismo ejemplo a ambos lados, información del futuro |
| | profundización | [Ensembles más allá de los árboles](algorithms/tree-based/complementary/ensembles_beyond_trees.ipynb) | Votación, *stacking* y *bagging* de cualquier modelo, con el conjunto de validación de esta parte |
| | práctica | **¿Sobrevive a un desplazamiento?** | Entrena un clasificador, como [k vecinos más cercanos](algorithms/neighbours/knn.ipynb), con 10 000 imágenes aplanadas de entrenamiento de MNIST. Mide su exactitud en el conjunto de prueba, y después con las mismas imágenes de prueba desplazadas 3 píxeles con la `shift_image` que escribiste en [numpy-mnist](https://github.com/avidaldo/numpy-mnist). Entrena otra vez añadiendo copias desplazadas al conjunto de entrenamiento, y vuelve a medir. ¿Hasta qué punto puedes fiarte de ese último número, y qué dice la diferencia sobre los conjuntos de prueba y las condiciones reales? Una [solución](practice/shift_solution.ipynb), para leerla cuando lo hayas intentado |
| | estándar | [Preparación de datos](../data-preparation/README.md#itinerario), sus cuatro notebooks | Valores ausentes, codificar categorías, escalado, y dónde termina la preparación de datos y empieza el modelado, cada paso dentro de los pipelines de esta parte. Su README es el siguiente paso; termina devolviéndote aquí, a la parte 4 |

### Parte 4 · Clasificación

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 16 | ★ básico | [Descenso de gradiente](ml-fundamentals/gradient_descent.ipynb) | Ajustar un modelo bajando cuesta abajo por su error: la tasa de aprendizaje, por qué importa el escalado, pasos por lotes, estocásticos y por minilotes; la idea detrás del ajuste de la regresión logística y de toda red neuronal, que no tienen una solución exacta |
| 17 | ★ básico | [Regresión logística](algorithms/linear-models/logistic_regression.ipynb) | La clasificación como una probabilidad: la sigmoide, una y varias variables, la frontera de decisión, más de dos clases |
| | profundización | [Naive Bayes, del teorema a un filtro de spam](complementary/naive-bayes/README.md) | Un clasificador que aprende contando, en tres notebooks: el teorema de Bayes con una palabra; un clasificador escrito a mano, idéntico al de scikit-learn; un filtro de spam comparado con la regresión logística |
| | profundización | [Máquinas de vectores de soporte](complementary/svm.ipynb) | El margen más amplio entre clases, vectores de soporte, márgenes blandos y `C`; kernels para fronteras que no son rectas; SVM para regresión |
| 18 | ★ básico | [Evaluar un clasificador](evaluation/classification_metrics.ipynb) | Exactitud (*accuracy*), precisión, exhaustividad (*recall*), F1, la matriz de confusión, ROC y AUC; elegir una métrica |
| | apoyo | [Iris: un flujo de trabajo multiclase](basic-workflows/complementary/iris_multiclass.ipynb) | Un flujo de trabajo de clasificación con tres clases: cuatro clasificadores comparados por validación cruzada, el elegido probado una sola vez; la matriz de confusión y el informe para tres clases; lo que no puede mostrar un dataset pequeño y fácil |
| | profundización | [Un clasificador a fondo (MNIST)](evaluation/complementary/mnist_classifier_in_depth.ipynb) | Un detector de dígitos entrenado con descenso de gradiente estocástico, medido con validación cruzada; un clasificador para diez clases: uno contra el resto frente a uno contra uno |
| 19 | estándar | [Cuando una clase es rara](evaluation/imbalanced_classes.ipynb) | Regiones de mamografías, el 2 % con una calcificación: la exactitud que obtiene un modelo que siempre predice «no», una referencia, curvas de precisión-exhaustividad, mover el umbral, pesos de clase |
| 20 | estándar | [Diabetes Pima](basic-workflows/pima_diabetes.ipynb) | Un flujo de trabajo de clasificación con datos reales: ceros que representan valores ausentes, rellenados dentro del pipeline; un umbral elegido para el cribado; por qué hay que leer un dataset antes de escribir un pipeline |
| | estándar | [Enfermedad de tiroides](https://github.com/avidaldo/thyroid), un ejemplo resuelto | Clasificación con tres clases desequilibradas: métricas, referencias y boosting |
