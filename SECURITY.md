# Seguridad · Security

## Reportar un problema · Reporting

Si encuentras una vulnerabilidad, repórtala en privado desde la pestaña **Security → Report a vulnerability** de este repositorio. No abras un issue público.

If you find a vulnerability, please report it privately from this repository's **Security → Report a vulnerability** tab. Please don't open a public issue.

## Qué recibe parches · Supported versions

Solo la versión publicada en `main`. · Only the version on `main`.

## Lo que hace la app con tus datos · What the app does with your data

- El retrato nunca sale del teléfono. Solo viaja el número de la semilla (13 caracteres) y su minuto.
- La ubicación se redondea a ~1 km antes de usarse y no se envía a ningún servidor.
- `semillas.php` guarda únicamente número, minuto y fecha de siembra; para frenar abusos usa una huella de IP con sal que se reinicia cada hora.
- The portrait never leaves the phone. Only the seed number (13 characters) and its minute are sent. Location is rounded to ~1 km and never sent to a server.

## Medidas · Measures

- Política de contenido (CSP) con hash de cada script en línea, generada en cada build.
- Cabeceras de seguridad en `.htaccess` (nosniff, Referrer-Policy, Permissions-Policy, frame-ancestors).
- Ningún texto que llega de fuera (QR, URL, servidor, APIs) se inserta como HTML.

Diseño, investigación y desarrollo: Héctor Cruz Juárez — https://hectorcruz.com.mx  
Colección Alchemy of Meaning.
