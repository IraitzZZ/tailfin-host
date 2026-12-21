<p align="center">
  <a href="https://tailfin.tailbd6ec4.ts.net/">
    <img src="https://tailfin.tailbd6ec4.ts.net/tailfin-flight.jpg" alt="A Tailfin airliner above the clouds at sunset" width="100%" />
  </a>
</p>

# Tailfin Host

I host [Tailfin](https://github.com/felixpy/tailfin) so people can try it in a browser:
[tailfin.tailbd6ec4.ts.net](https://tailfin.tailbd6ec4.ts.net/).

This is an unofficial hosting project by [IraitzZZ](https://github.com/IraitzZZ). It isn't part of
the original project and isn't maintained by its author, Felix Yang.

## What's here

This repo holds the privacy page for my hosted site and a small Python server template. The game
itself and its assets remain in the [original Tailfin repository](https://github.com/felixpy/tailfin).

- [Privacy policy](hosting/privacy.html)
- [Python server template](hosting/server.py)
- [Tailfin's MIT license](hosting/TAILFIN-LICENSE.txt)

Tailfin's MIT license covers the project code. Assets, data, audio, fonts, trademarks, and external
services may have separate terms; see the [upstream third-party notes](https://github.com/felixpy/tailfin/blob/main/docs/third-party.md).

The privacy page follows the browser language when it is set to English, Spanish, French, German,
or Brazilian Portuguese.

## Run the server template

Build Tailfin first, then point the template at the generated `dist` folder:

```sh
TAILFIN_SITE_DIR="/path/to/dist" python hosting/server.py
```

It serves the site on `127.0.0.1:8080` and sets long cache headers for versioned assets. A separate
proxy or tunnel is needed to make it reachable from the internet.
