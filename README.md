## Alumnos:
- Jerez Franco Leonardo
- Morales Soria Santiago Alejandro
- Salim Eduardo Augusto
- Sanchez Molina Camila Fernanda

## Como correr los tests

a) Ubicar todos los archivos en el mismo directorio

b) Escribir segun el test a realizar:

- Ejecutar todos los tests del proyecto
```
python -m unittest
```

- Ejecuta todos los tests del proyecto (modo detallado)
```
python -m unittest -v
```
- Ejecuta todos los tests de un archivo individual (ejemplo: tests de la tienda)
```
python -m unittest -v test_tienda
```
- Ejecuta todos los tests de una clase (si el archivo contuviera varias clases)
```
python -m unittest -v test_tienda.TestTienda
```
- Ejecuta todos los tests para una funcion (`<funcion>`) especifica para una clase especifica (ejemplo: tests de la tienda)
```
python -m unittest -v test_tienda.TestTienda.<funcion>
```

- Permite ver el porcentaje de cobertura (requiere instalar `coverage`)
```
# Se puede instalar coverage con "pip install coverage"
coverage report -m
```

## Preguntas conceptuales

1) 
- ¿Puedes identificar pruebas de unidad y de integración en la práctica que se realizó?

Sí, podemos identificar tanto pruebas de unidad como pruebas de integración.
**Pruebas de unidad:** test_constructor() verifica creación de un objeto Producto, mientras que test_buscar_producto() y test_eliminar_producto() comprueban el comportamiento de métodos de la clase Tienda.

**pruebas de integración:** al crear un objeto Producto, agregarlo a una Tienda mediante agregar_producto() y posteriormente buscarlo mediante buscar_producto(), estamos comprobando la interacción entre las clases Producto y Tienda.

2) 
- ¿Podría haber escrito las pruebas primero antes de modificar el código de la aplicación? 

Sí, podría haber escrito las pruebas antes de modificar el código de la aplicación.
Normalmente hacemos:

Escribo el código --> ejecuto el programa --> escribo las pruebas --> corrijo errores 
 
- ¿Cómo sería el proceso de escribir primero los tests? Describe el proceso con tus palabras.

El proceso consiste primero en definir qué comportamiento esperamos del programa y escribir una prueba que lo compruebe. Al ejecutar la prueba, inicialmente debería fallar porque la funcionalidad todavía no está implementada. Luego se modifica el código de la aplicación para implementar solamente lo necesario para que la prueba pase. Finalmente, se puede mejorar el código manteniendo el mismo comportamiento y se vuelven a ejecutar las pruebas para comprobar que todo continúa funcionando correctamente.

3)
- En lo que va del trabajo práctico, ¿puedes identificar 'Controladores' y 'Resguardos'? 

**Controladores:** Son los elementos que dirigen o ejecutan la prueba. En nuestro caso, el código del test.

**Los resguardos:** el Mock utilizado como sustituto de un objeto Producto permite evitar depender de la implementación real de Producto y controlar las interacciones necesarias durante la prueba. Funciona como sustituto del Producto real.

- ¿Qué es un “test double”? ¿Hay otros nombres para los objetos/funciones simulados? 

**test double** es un objeto utilizado durante una prueba para reemplazar temporalmente a un componente real. En nuestro caso: producto_mock = Mock(), reemplaza al Producto real.

Existen diferentes tipos de test doubles, entre ellos los Dummy, Stub, Mock, Fake y Spy. Cada uno tiene una finalidad diferente. En este punto utilizamos principalmente un Mock, porque necesitamos verificar que el método actualizar_precio() sea llamado correctamente y con el valor calculado por aplicar_descuento().

4)
- Defina usando palabras propias y según la práctica realizada qué es un fixture. 

Un ***fixture*** nos ayuda a preparar todo lo que vamos a necesitar antes de correr cada prueba. En nuestro caso usamos el método setUp() de unittest para armar una tienda con productos lista para probar. 

- ¿Qué ventajas ve en el uso de fixtures? 

Esto nos permite no repetir código en cada test, mantenemos las pruebas más ordenadas y nos aseguramos de que cada una empiece desde cero con su propio entorno.

- ¿Qué enfoque de diseño de pruebas estaríamos aplicando (caja negra/blanca)?

En las pruebas realizadas predomina el enfoque de caja negra, porque se verifica el comportamiento observable de los métodos de la clase Tienda, como agregar, buscar y eliminar productos, sin comprobar directamente su implementación interna. El método setUp() solamente prepara los datos iniciales para ejecutar las pruebas.

- Explique los conceptos de Setup y Teardown en testing. 

**Setup** es la etapa en la que se prepara el entorno necesario para ejecutar una prueba; en unittest se implementa mediante ***setUp()***. 
**Teardown** es la etapa de limpieza posterior a la prueba y se implementa mediante ***tearDown()***. 

En este trabajo usamos setUp() para crear una tienda con productos antes de cada test. No necesitamos un tearDown() porque no utilizamos recursos externos que deban cerrarse o liberarse manualmente.


5)
- ¿Realizó una prueba de cobertura completa? ¿Qué tipo de cobertura utilizó? 

No. Las pruebas comprueban los comportamientos definidos en los casos de prueba, pero pueden quedar sentencias, condiciones o excepciones sin ejecutar. Por lo que no se realizo una  cobertura completa, pero sí suficiente para garantizar que las funcionalidades críticas y las excepciones se comporten como se espera. Tampoco hemos probado todos los escenarios posibles.

Con los tests actuales verificamos principalmente comportamientos funcionales.  Se alcanzó cobertura de sentencias y ramas sobre las clases Producto y Tienda, porque verificamos que las líneas y condiciones principales se ejecuten. Además, hicimos cobertura de excepciones, comprobamos que se lancen los errores correctos en situaciones inválidas.


- ¿Puede describir una situación de desarrollo para este caso en donde se plantee pruebas de 
integración ascendente? Describa la situación. 

Probar primero Producto.actualizar_precio(), luego los métodos de Tienda que buscan y modifican productos y, finalmente, integrar esas funcionalidades con calcular_total_carrito().
