<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1402" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1402" width="120"></p>

# ARA 1402 — Observatorio de Lluvias de Meteoros

**Las ocho grandes lluvias de meteoros anuales, ordenadas para tu cielo de esta noche: radiante, pico, ZHR y plan de observación, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1402/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1402 cataloga las principales lluvias de meteoros anuales — Cuadrántidas, Líridas, Eta Acuáridas, Perseidas, Oriónidas, Leónidas, Gemínidas y Úrsidas — cada una con constelación del radiante, fecha del pico, ventana activa, ZHR, velocidad de entrada y cuerpo padre. Dada una fecha, tu latitud y una iluminación lunar opcional, calcula para cada lluvia: días hasta el próximo pico, un factor de actividad (distancia al pico dentro de la ventana activa), la altitud máxima del radiante en tu latitud y una tasa visible estimada por hora. Después ordena las lluvias para esa noche y arma un plan de observación: mejores horas, hacia qué lado culmina el radiante y consejos prácticos (lugar oscuro, recostarse, mirar a ~45° del radiante, adaptar los ojos, protegerse de una Luna brillante).

La estimación es transparente: `visibles/h = ZHR × actividad × factor de altitud del radiante × factor lunar × 0,6` (factor de observador típico frente a la definición ideal del ZHR).

- Interfaz de campo de estelas fugaces cuya densidad sigue la tasa estimada de la noche; haz clic en una ficha para fijar la lluvia
- Gráfico anual de ZHR por fecha de pico generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, cero dependencias (solo biblioteca estándar de Python)

## Interfaz

![ARA 1402](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1402 demo
./bin/ara1402 demo --lang es        # también: --lang pt
./bin/ara1402 plan exemplo/observacao.json
./bin/ara1402 grafico assets/grafico.svg
./bin/ara1402 serve   # http://127.0.0.1:14020
make check
```

## Demo determinista

Fecha de referencia fija 2026-12-13, latitud −23,5, iluminación lunar 0,2: víspera del pico de las Gemínidas. La salida de `./bin/ara1402 demo` (en inglés; usa `--lang es` para español) es:

```text
ARA 1402 — Meteor Shower Watch (demo, 2026-12-13)
date 2026-12-13 · latitude -23.5 · Moon 0.2 · active 1/8
- Geminids         peak 12-14  ZHR 150  est. visible/h  37.8  (good, radiant Gemini)
- Ursids           peak 12-22  ZHR  10  est. visible/h   0.0  (inactive, radiant Ursa Minor)
- Quadrantids      peak 01-03  ZHR 110  est. visible/h   0.0  (inactive, radiant Boötes)
- Lyrids           peak 04-22  ZHR  18  est. visible/h   0.0  (inactive, radiant Lyra)
- Eta Aquariids    peak 05-06  ZHR  50  est. visible/h   0.0  (inactive, radiant Aquarius)
- Perseids         peak 08-13  ZHR 100  est. visible/h   0.0  (inactive, radiant Perseus)
- Orionids         peak 10-21  ZHR  20  est. visible/h   0.0  (inactive, radiant Orion)
- Leonids          peak 11-17  ZHR  15  est. visible/h   0.0  (inactive, radiant Leo)
best tonight: Geminids 37.8/h · next peak: Geminids in 1 days (2026-12-14)
```

## Ejemplo de entrada

Mira [`exemplo/observacao.json`](exemplo/observacao.json):

```json
{
  "date": "2026-12-13",
  "latitude": -23.5,
  "moon_illumination": 0.2
}
```

`moon_illumination` es opcional (0 = Luna nueva, 1 = Luna llena; predeterminado 0).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1402","porta":14020}` |
| GET | `/api/demo` | plan demo determinista (2026-12-13) |
| POST | `/api/plan` | plan para `{"date":"2026-12-13","latitude":-23.5,"moon_illumination":0.2}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

Las pruebas cubren el catálogo, las ventanas activas (incluida la ventana de las Cuadrántidas que cruza el año nuevo), efectos de latitud y Luna, ordenación, bandas de clasificación, casos de error, determinismo del gráfico y la página/READMEs trilingües (mismo conjunto de claves i18n en EN/PT/ES).

## Privacidad

Funciona solo en `127.0.0.1:14020`, sin conexión, sin telemetría, sin CDN y sin nube. Tu fecha y latitud nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

El ZHR es un valor de **cielo ideal**: supone el radiante en el cenit bajo un cielo oscuro perfecto de magnitud 6,5, así que casi nadie ve el ZHR completo. Las tasas reales varían con nubes, contaminación lumínica, altura del radiante, fase de la Luna, el humor de la lluvia año a año (las Leónidas, famosamente, solo se vuelven tormenta en años raros) y pura suerte. Las fechas de pico cambian cerca de un día de año en año, y este planificador usa valores típicos de catálogo, no una efeméride en vivo ni pronóstico del tiempo. Trata la estimación como guía de planificación, no como promesa, y consulta un almanaque actual antes de conducir lejos hasta un lugar oscuro.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
