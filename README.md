# Cipher Hashes - Laboratorio Hashes y Firmas Digitales

## Descripcion del proyecto

Este laboratorio implementa dos capas de proteccion criptografica para MediSoft, una empresa que distribuye software medico a hospitales. El escenario simula un ataque real donde un mirror no oficial modifica archivos de actualizacion.

---

## Instrucciones de instalacion y uso

### Requisitos

- pycryptodome

### Instalar dependencias

```bash
pip install pycryptodome
```

### Orden de ejecucion de archivos

```bash
# Problema 1: comparar algoritmos hash
python explorar_hashes.py

# Problema 2: verificar contrasenas contra HIBP
python hibp_check.py

# Problema 3: generar manifiesto y verificar archivos
python generar_manifiesto.py
python verificar_paquete.py

# Problema 4: generar claves RSA y firmar el manifiesto
python generar_claves_rsa.py
python firmar_manifiesto.py

# Problema 5: verificar la firma digital
python verificar_firma.py
```

---

## Ejemplos de ejecucion

### explorar_hashes.py
![explorar hashes](ejemplos_ejecucion/explorar_hashes.png)

### hibp_check.py
![](ejemplos_ejecucion/hibp.png)

### generar_manifiesto.py
![](ejemplos_ejecucion/generar_manifesto.png)


### verificar_paquete.py, archivo sin modificar
No tengo foto, debería verse así:
```
  [OK]     medisoft_installer.bin
  [OK]     config_defaults.json
  [OK]     diagnostico_modulo.dll
  [OK]     licencia.txt
  [OK]     checksums_anteriores.dat

Todos los archivos estan bien.
```

### verificar_paquete.py despues de modificar un byte en licencia.txt
![](ejemplos_ejecucion/ver_paque_modf.png)


### verificar_firma.py, despues de cambiar un caracter en SHA256SUMS.txt
![](ejemplos_ejecucion/ver_firma_invalido.png)

---

## Respuestas a las preguntas de analisis

### Problema 1

**¿Cuantos bits cambiaron entre los dos hashes SHA-256? ¿Que propiedad demuestra esto?**

Cambiaron 120 de 256 bits (46.9%). Solo se modifico una letra (`M` -> `m`) en la entrada, pero casi la mitad del hash cambio completamente. Esto demuestra el **efecto avalancha**: un cambio minimo en la entrada produce un hash totalmente diferente, lo que hace imposible inferir relaciones entre entradas a partir de sus hashes.

**¿Por que MD5 es inseguro para integridad de archivos?**

MD5 produce solo 128 bits de salida. Esto lo hace vulnerable por dos razones:
1. El espacio de posibles hashes es mas pequeno (2^128), lo que facilita encontrar colisiones.
2. Ya existen ataques practicos demostrados donde dos archivos distintos producen exactamente el mismo hash MD5. Un atacante podria sustituir un archivo legítimo por uno malicioso con el mismo MD5, y el sistema no lo detectaria. SHA-256 con 256 bits no tiene colifsiones conocidas.

---

### Problema 2

**¿Por que SHA-256 directo sobre contrasenas es inseguro?**

Porque funciones como SHA-256 son muy rapidas y deterministicas. Esto permite que los atacantes precalculen los hashes de millones de contrasenas comunes y los guarden en tablas (tablas rainbow). Como se demostro con HIBP, contrasenas como "admin" o "123456" aparecen millones de veces en filtraciones publicas con su hash ya calculado.

Para almacenar contrasenas se debe usar Argon2id o bcrypt, que son lentos por diseno e incluyen un salt unico por usuario, haciendo inutil cualquier tabla precalculada.

---

### Problema 5

**¿Por que la firma sigue siendo valida si modificamos un byte de un archivo del paquete?**

Porque la firma digital protege el contenido de SHA256SUMS.txt (el manifiesto), no los archivos del paquete directamente. Si se modifica licencia.txt pero no se toca SHA256SUMS.txt, el manifiesto sigue siendo identico y por lo tanto la firma sigue siendo valida.

**¿Que sucede al ejecutar verificar_paquete.py?**

verificar_paquete.py recalcula el SHA-256 de cada archivo y lo compara contra el valor almacenado en el manifiesto. Al haber un byte diferente en licencia.txt, el hash recalculado no coincide con el esperado y muestra "[FALLO]". Esto demuestra que las dos verificaciones son complementarias.
- "verificar_firma.py" responde la pregunta ¿el manifiesto viene de MediSoft y no fue alterado?
- "verificar_paquete.py" responde la pregunta ¿los archivos coinciden con lo que dice el manifiesto?

Un atacante tendria que comprometer ambas cosas, modificar los archivos, recalcular los hashes en el manifiesto Y volver a firmarlo con la clave privada de MediSoft (lo cual no puede hacer porque no tiene acceso a ella).
