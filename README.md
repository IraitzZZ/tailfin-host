# Tailfin Host

Repositorio de apoyo para el alojamiento web independiente de Tailfin de
[IraitzZZ](https://github.com/IraitzZZ).

🎮 [Abrir el juego](https://tailfin.tailbd6ec4.ts.net/)

Este alojamiento no es oficial ni está afiliado al autor del juego. El proyecto original, creado
por Felix Yang, está en [github.com/felixpy/tailfin](https://github.com/felixpy/tailfin).
Este repositorio reúne la política de privacidad publicada y una plantilla genérica de servidor;
el código y los recursos completos del simulador permanecen en el repositorio original.

## Contenido

- [`hosting/privacy.html`](hosting/privacy.html): política de privacidad del alojamiento.
- [`hosting/server.py`](hosting/server.py): servidor estático Python de ejemplo para servir una
  carpeta `dist` en localhost, con caché para recursos versionados y sin registros HTTP propios.
- [`hosting/TAILFIN-LICENSE.txt`](hosting/TAILFIN-LICENSE.txt): aviso MIT del código de Tailfin.

El código de Tailfin está bajo MIT; los modelos, fuentes, datos, audio y servicios externos pueden
tener condiciones separadas. Consulta la [licencia original](hosting/TAILFIN-LICENSE.txt) y la
[documentación de terceros](https://github.com/felixpy/tailfin/blob/main/docs/third-party.md).

## Probar la plantilla

Con Python 3, desde la carpeta que contiene el `dist` generado por Tailfin:

```sh
TAILFIN_SITE_DIR="$PWD/dist" python hosting/server.py
```

El ejemplo escucha solo en `127.0.0.1:8080`. Para publicarlo en internet hace falta configurar un
proxy o túnel por separado.
