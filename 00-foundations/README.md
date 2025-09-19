## 🧠 Fundamentos — Regresión Lineal desde Cero

### 🧩 Qué es un modelo lineal

* Función con parámetros:

  $$
  \hat y = w·x + b
  $$
* `w` → pendiente (cuánto cambia y cuando x sube 1)
* `b` → intercepto (valor de y cuando x=0)

---

### ⚡ Cómo aprende:&#x20;

1. Inicializamos `w` y `b` con valores aleatorios.
2. Predecimos (`y_pred = w*x + b`)
3. Calculamos el error (**loss**):

   $$
   MSE = \text{mean}((\hat y - y)^2)
   $$
4. Calculamos gradientes (derivadas de MSE):

   $$
   \frac{dL}{dw}=2\cdot\text{mean}((\hat y - y)\cdot x)
   \qquad\frac{dL}{db}=2\cdot\text{mean}(\hat y - y)
   $$
5. Actualizamos parámetros:

   $$
   w = w - lr \cdot \frac{dL}{dw}
   \qquad
   b = b - lr \cdot \frac{dL}{db}
   $$

Repetimos estos pasos en bucle (epochs) hasta que la pérdida deje de bajar → **convergencia**.

---

### 📊 Qué esperas ver

* La **línea roja** encajando cada vez mejor los puntos.
* La **loss bajando** de forma suave.
* `w` y `b` acercándose a los valores reales que generaron los datos.

---

### 🎯 Qué aprendiste

* Cómo funciona un modelo paramétrico simple.
* Qué es la función de pérdida (MSE).
* Cómo el gradient descent ajusta parámetros para minimizarla.
* Qué significa que un modelo “ha aprendido”.

---
