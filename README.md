# CLI_games

Seis juegos sencillos para jugar en la terminal. Solo usan Python 3 y la librería estándar (`random`); no hay dependencias ni instalación.

Con `juegos.py` tienes un único menú que lanza los seis. Cuando termines un juego (escribe `n`), vuelves al menú.

## Juegos

| Juego | Archivo | Cómo jugar |
| --- | --- | --- |
| Adivina el número | `adivina_numero.py` | Adivina un número entre 1 y el límite del modo elegido. |
| Piedra, papel o tijera | `piedra_papel_tijera.py` | Elige 1/2/3 o escribe el nombre; la opción 4 juega varias partidas seguidas. |
| Par o impar | `par_impar.py` | Elige par o impar y un número del 1 al 10; gana si la suma coincide. |
| Dados | `dados.py` | Adivina el número del 1 al 6 que saca el dado (opción 5 para varios jugadores). |
| Cara o cruz | `cara_cruz.py` | Elige cara o cruz y acierta lo que sale. |
| Ruleta rusa | `ruleta_rusa.py` | Simulación de texto: elige una casilla del 1 al 6 y evita la perdedora. |

Todos llevan marcador y preguntan al final si quieres jugar otra vez (`s/n`).

En todos puedes ver las reglas completas sin salir del juego: escribe `0` en *Adivina el número*, `5` en *Piedra, papel o tijera*, `2` en *Dados* y *Ruleta rusa*, `3` en *Cara o cruz* o `como se juega` en *Par o impar*. En cualquiera también valen `cómo se juega`, `reglas` y `ayuda`.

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
python3 juegos.py            # menú con los seis juegos
python3 juegos.py 1          # entrar directo a un juego (1 a 6); 7 para salir
```

También puedes seguir lanzando cada juego por separado:

```bash
python3 adivina_numero.py
python3 piedra_papel_tijera.py
python3 par_impar.py
python3 dados.py
python3 cara_cruz.py
python3 ruleta_rusa.py
```

Desde otra carpeta:

```bash
python3 /home/tirso/CLI_games/adivina_numero.py
```

## Comprobación rápida

```bash
python3 -m py_compile juegos.py adivina_numero.py piedra_papel_tijera.py par_impar.py dados.py cara_cruz.py ruleta_rusa.py
```
