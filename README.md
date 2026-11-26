# proyectos_python

Proyectos pequeños en Python. Por ahora contiene un juego de terminal.

## adivina_numero.py

El ordenador piensa un número y tú intentas adivinarlo. Si se acaban los intentos, pierdes; al final se muestra el marcador de partidas ganadas y perdidas.

### Modos

| Modo | Opción | Rango | Intentos |
| --- | --- | --- | --- |
| Fácil | `1` o `facil` | 1-20 | 5 |
| Medio | `2` o `medio` | 1-40 | 6 |
| Difícil | `3` o `dificil` | 1-60 | 7 |
| Master | `4` o `master` | 1-80 | 8 |
| Pro | `5` o `pro` | 1-100 | 9 |

También se puede escribir el rango, por ejemplo `1,20`, o `salir` para terminar.

Tras cada intento el juego indica si el número es mayor o menor. Después de cada partida pregunta si quieres jugar otra vez (`s/n`).

## Uso

Requiere Python 3. No hay dependencias ni instalación.

```bash
python3 adivina_numero.py
```

Desde otra carpeta:

```bash
python3 /ruta/a/proyectos_python/adivina_numero.py
```

## Comprobación rápida

```bash
python3 -m py_compile adivina_numero.py
```
