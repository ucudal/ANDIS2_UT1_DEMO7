<!-- markdownlint-disable MD033 -->
<!-- markdownlint-disable-next-line MD041 -->
<img src="https://www.ucu.edu.uy/plantillas/images/logo_ucu.svg" alt="UCU"
width="200"/>

# Universidad Católica del Uruguay

## Análisis y diseño de aplicaciones II

<br/>

# Demo de eficiencia de energía

Esta demo tiene varias aplicaciones que demuestran el concepto de [eficiencia
energética](https://github.com/ucudal/ANDIS_Conceptos/tree/main/4_Conceptos). El
consumo de energía no se mide directamente sino a través de *proxys*.

Vean [este archivo](./commands.azcli) para ejecutar las demos.

## CPU

El programa [`cpu_demo`](/cpu_demo.py) realiza cálculos durante cierto tiempo
para simular uso intensivo del procesador. Sin parámetros se usa la función
`busy_work()` que no cede nunca el uso del procesador y con el parámetro
`efficient` se usa la función `efficient_work()` que cada cierto tiempo usa
[`time.sleep()`](https://docs.python.org/3/library/time.html#time.sleep)para
ceder el uso del procesador a otros procesos.

## Disco

El programa `disk_demo.py` escribe a disco un archivo de 50 MB con caracteres
aleatorios. Sin parámetros se usa la función `write_inefficient()` y con el
parámetro `efficient` se usa la función `write_erfficient()`.

* La función `write_inefficient` escribe bloques de 1 KB en un archivo y usa
  [`flush()`](https://docs.python.org/3/library/io.html#io.IOBase.flush) luego
  de cada escritura para evitar que se use un *buffer*; cada 256 bloques usa
  [`fsync()`](https://docs.python.org/3/library/os.html#os.fsync) para forzar la
  escritura del archivo a disco. La combinación de ambas fuerza la escritura
  frecuente a disco, lo cual es costoso en términos de procesamiento y energía.

* La función `write_efficient` también escribe bloques de 1KB en un archivo pero
  usa un *buffer* que almacena hasta 1MB; recién cuando se completa el *buffer*
  se escribe efectivamente el archivo a disco. Esto reduce drásticamente la
  cantidad de escrituras a disco, que es más eficiente en términos de
  procesamiento y energía.

## Red

El programa [`net_demo.py`](./net_demo.py) envía solicitudes al servidor web
[`server_demo.py`](./server_demo.py). Sin parámetros se usa la función
`inefficient_client()` que envía las solicitudes una a una sin pausa. Con el
parámetro `efficient` se usa la función `efficient_client` que envía las
solicitudes en lotes con una pausa entre ellos.
