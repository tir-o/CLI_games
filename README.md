# .CLI_games

Tres juegos sencillos para jugar en la terminal. Solo usan Python 3 y la librería estándar (`random`); no hay dependencias ni instalación.

## Juegos

| Juego | Archivo | Cómo jugar |
| --- | --- | --- |
| Adivina el número | `adivina_numero.py` | Adivina un número entre 1 y el límite del modo elegido. |
| Piedra, papel o tijera | `piedra_papel_tijera.py` | Elige 1/2/3 o escribe el nombre; la máquina elige al azar. |
| Par o impar | `par_impar.py` | Elige par o impar y un número del 1 al 10; gana si la suma coincide. |

Los tres llevan marcador y preguntan al final si quieres jugar otra vez (`s/n`).

### Modos de `adivina_numero.py`

| Modo | Opción | Rango | Intentos |
| --- | --- | --- | --- |
| Fácil | `1` o `facil` | 1-20 | 5 |
| Medio | `2` o `medio` | 1-40 | 6 |
| Difícil | `3` o `dificil` | 1-60 | 7 |
| Master | `4` o `master` | 1-80 | 8 |
| Pro | `5` o `pro` | 1-100 | 9 |

También se puede escribir el rango, por ejemplo `1,20`, o `salir` para terminar. Tras cada intento el juego indica si el número es mayor o menor.

## Uso

```bash
python3 adivina_numero.py
python3 piedra_papel_tijera.py
python3 par_impar.py
```

Desde otra carpeta:

```bash
python3 /home/tirso/.CLI_games/adivina_numero.py
```

## Comprobación rápida

```bash
python3 -m py_compile adivina_numero.py piedra_papel_tijera.py par_impar.py
```
