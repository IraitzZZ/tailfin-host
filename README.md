<p align="center">
  <a href="https://tailfin.tailbd6ec4.ts.net/">
    <img src="https://tailfin.tailbd6ec4.ts.net/tailfin-flight.jpg" alt="Avión de Tailfin sobre las nubes al atardecer" width="100%" />
  </a>
</p>

<h1 align="center">TAILFIN HOST</h1>

<p align="center">
  Un simulador de vuelo global, alojado de forma independiente para jugar desde el navegador.
</p>

<p align="center">
  <a href="https://tailfin.tailbd6ec4.ts.net/">✈️ Jugar ahora</a>
  ·
  <a href="https://github.com/felixpy/tailfin">Proyecto original</a>
  ·
  <a href="https://github.com/IraitzZZ">GitHub de Iraitz</a>
</p>

---

## ¿Qué es este repo?

Este repositorio reúne los archivos específicos del alojamiento de Tailfin de
[IraitzZZ](https://github.com/IraitzZZ): la política de privacidad publicada y una plantilla de
servidor estático ligera.

**Es un alojamiento independiente, no una versión oficial de Tailfin ni un proyecto afiliado a su
autor.** El simulador completo y sus recursos están en el [repositorio original de Felix Yang](https://github.com/felixpy/tailfin).

## Enlaces

| | |
| --- | --- |
| 🎮 **Juego** | [Abrir Tailfin en el navegador](https://tailfin.tailbd6ec4.ts.net/) |
| 🛩️ **Proyecto original** | [felixpy/tailfin](https://github.com/felixpy/tailfin) |
| 👤 **Alojamiento** | [IraitzZZ en GitHub](https://github.com/IraitzZZ) |
| 🔒 **Privacidad** | [Leer la política](hosting/privacy.html) |
| 📜 **Licencia** | [MIT del código original](hosting/TAILFIN-LICENSE.txt) |

## Probar la plantilla local

Necesitas Python 3 y una carpeta `dist` con el sitio estático. Desde la raíz de este repo:

```sh
TAILFIN_SITE_DIR="/ruta/a/dist" python hosting/server.py
```

Después abre <http://127.0.0.1:8080>. El ejemplo solo escucha en localhost y aplica caché larga a
los recursos con nombre versionado.

## Privacidad y atribución

La plantilla no escribe registros HTTP propios. La web y sus proveedores externos pueden tratar
datos técnicos de conexión; la política explica qué se guarda en el navegador y qué solicitudes
realiza el juego.

El código de Tailfin se distribuye bajo MIT y conserva su aviso de copyright. Los modelos, fuentes,
datos, audio, marcas y servicios externos pueden tener términos separados; revisa la
[documentación de terceros del proyecto](https://github.com/felixpy/tailfin/blob/main/docs/third-party.md).

---

<p align="center"><sub>Proyecto comunitario · Alojamiento web por Iraitz · Tailfin original por Felix Yang</sub></p>
