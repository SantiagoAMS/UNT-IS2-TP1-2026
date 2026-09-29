## Alumnos:
- Jerez Franco Leonardo
- Morales Soria Santiago Alejandro
- Salim Eduardo Augusto
- Sanchez Molina Camila Fernanda

## Como correr los tests
Escribir en la terminal:

```
python -m unittest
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
- ¿Qué ventajas ve en el uso de fixtures? ¿Qué enfoque de diseño de pruebas estaríamos 
aplicando (caja negra/blanca)? 
- Explique los conceptos de Setup y Teardown en testing. 


5)
- ¿Realizó una prueba de cobertura completa? ¿Qué tipo de cobertura utilizó? 
- ¿Puede describir una situación de desarrollo para este caso en donde se plantee pruebas de 
integración ascendente? Describa la situación. 