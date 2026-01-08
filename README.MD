# Tarea Dev Junior - Ruuf

## 🎯 Objetivo

El objetivo de este ejercicio es poder entender tus habilidades como programador/a, la forma en que planteas un problema, cómo los resuelves y finalmente cómo comunicas tu forma de razonar y resultados.

## 🛠️ Problema

El problema a resolver consiste en encontrar la máxima cantidad de rectángulos de dimensiones "a" y "b" (paneles solares) que caben dentro de un rectángulo de dimensiones "x" e "y" (techo).

## 🚀 Cómo Empezar

### Opción 1: Solución en TypeScript
```bash
cd typescript
npm install
npm start

```

### Opción 2: Solución en Python (Mi elección)

Para ejecutar la solución principal:

```bash
cd python
python3 main.py

```

Para ejecutar el Bonus 1 (Techo Triangular):

```bash
cd python
python3 bonus_uno.py

```

## ✅ Casos de Prueba

Tu solución debe pasar los siguientes casos de prueba:

* Paneles 1x2 y techo 2x4 ⇒ Caben 4
* Paneles 1x2 y techo 3x5 ⇒ Caben 7
* Paneles 2x2 y techo 1x10 ⇒ Caben 0

---

## 📝 Tu Solución

Acá les comparto el video donde explico mi razonamiento lógico y cómo llegué a la solución:

👉 **LINK YOUTUBE: https://youtu.be/Vudk4c9WEpE**

### Explicación de la Solución Base

Al analizar el problema, identifiqué que una aproximación puramente matemática (`Área_Techo / Área_Panel`) es incorrecta porque ignora las restricciones geométricas y los espacios muertos inevitables.

Diseñé un algoritmo basado en una **Estrategia "Divide y Vencerás" con Rotación de Bordes**, que opera bajo la siguiente lógica:

1. **Llenado del Bloque Principal:** El algoritmo primero intenta maximizar el espacio central alineando la mayor cantidad de paneles en una orientación uniforme.
2. **Gestión de Espacios Residuales (La "L"):** Al llenar el centro, el espacio sobrante siempre forma una "L" invertida (un remanente a la derecha y otro abajo).
* **El Problema:** Usualmente, los paneles en su orientación original no caben en estos bordes angostos.
* **La Solución:** El algoritmo detecta estos residuos y prueba sistemáticamente rellenarlos con **paneles rotados 90 grados**. Esto es clave para resolver casos como el techo de 3x5, donde el séptimo panel solo cabe si se gira en el borde inferior.


3. **Evaluación de Escenarios:** Como no existe una única orientación óptima de inicio, el código simula 4 escenarios de llenado:
* Inicio Vertical + Rellenar Borde Derecho.
* Inicio Vertical + Rellenar Borde Inferior.
* Inicio Horizontal + Rellenar Borde Derecho.
* Inicio Horizontal + Rellenar Borde Inferior.


Finalmente, retorna el máximo absoluto (`max()`) de estas combinaciones.
---

## 💰 Bonus (Opcional)

Si completaste alguno de los ejercicios bonus, explica tu solución aquí:

### Bonus Implementado

**Opción 1: Techo Triangular (Isósceles)**
El código se encuentra en el archivo `bonus_uno.py`.

### Explicación del Bonus

El desafío principal del techo triangular es que el ancho disponible no es constante; disminuye linealmente a medida que aumenta la altura. Esto invalida la lógica de bloques rectangulares del ejercicio anterior.

Para resolverlo, implementé una solución basada en **Programación Dinámica y Recursividad**:

1. **Construcción por Niveles ("Piso por Piso"):** En lugar de una fórmula cerrada, el algoritmo decide iterativamente qué hacer en la altura actual ().
2. **Decisión Binaria:** En cada nivel, evalúa dos caminos posibles:
* Opción A: Colocar una fila de paneles verticales.
* Opción B: Colocar una fila de paneles horizontales.
3. **Cálculo Geométrico:** Utiliza semejanza de triángulos (Teorema de Thales) para calcular el ancho disponible exacto en la nueva altura () después de colocar una fila.
4. **Optimización (Memorización):** Dado que existen múltiples combinaciones de filas que pueden llevar a la misma altura, utilicé el decorador `@lru_cache`. Esto almacena en memoria los resultados de alturas ya calculadas, convirtiendo una complejidad exponencial en una ejecución lineal eficiente.

---

## 🤔 Supuestos y Decisiones

Durante el desarrollo tomé las siguientes decisiones de diseño:

1. **Manejo de Orientación:** Asumí que no hay una orientación predefinida obligatoria. Por lo tanto, mi función `calculate_panels` prueba internamente empezar tanto con el panel vertical como horizontal y se queda con la mejor opción.
2. **Validación de Inputs:** El algoritmo asume que las dimensiones son enteros positivos (`int`), consistente con la firma de la función solicitada.
3. **Rendimiento en el Bonus:** Para el ejercicio del triángulo, decidí aumentar el límite de recursión (`sys.setrecursionlimit`) para prevenir errores en casos de techos muy altos donde la profundidad de la recursión podría exceder el estándar de Python.