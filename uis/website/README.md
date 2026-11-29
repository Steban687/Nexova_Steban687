# Web corporativa — Nexova Solutions

Sitio estático: landing page y formulario de candidatura. HTML semántico + Tailwind CSS + JavaScript (módulos ES), sin framework.

## Estructura

| Archivo                              | Contenido                                                                                            |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| `index.html` / `en/index.html`       | Landing: cabecera, hero, servicios, por qué Nexova, contacto y pie de página                         |
| `application.html` / `en/apply.html` | Formulario de candidatura ES/EN; valida en el navegador y simula el envío sin conectar a un servidor |
| `aplicar.html`                       | Redirección de compatibilidad a `application.html`                                                   |
| `js/validation.js`                   | Reglas de validación (puras, ES/EN)                                                                  |
| `js/form.js`                         | Conecta el formulario con la validación: errores por campo, resumen, filas de idiomas                |
| `js/site.js`                         | Menú móvil y año del pie                                                                             |
| `src/input.css`                      | Entrada de Tailwind                                                                                  |
| `css/styles.css`                     | CSS generado por Tailwind; se versiona para que el sitio funcione con cualquier servidor estático    |

## Desarrollo (desde la raíz del repositorio)

```bash
npm install
npm run dev          # http://localhost:4173 (sirve uis/website)
npm run watch:css    # recompila Tailwind al editar HTML/JS
npm run build:css    # regenera css/styles.css (ejecútalo antes de commitear cambios de estilos)
npm test             # tests de la validación (node:test)
```

### Auditoría pública desde Codespaces

En este Codespace, inicia el servidor desde la raíz del repositorio con `npm run dev` y abre:

**https://expert-train-vprrp9w56v45hw4r9-4173.app.github.dev/**

El puerto **4173** debe tener visibilidad **Public** en la pestaña **Ports** de Codespaces. La URL funciona mientras este Codespace esté activo y el servidor siga ejecutándose; la dirección puede cambiar al crear otro Codespace. Si hace falta volver a habilitar el acceso público desde la CLI:

```bash
gh codespace ports visibility 4173:public --codespace expert-train-vprrp9w56v45hw4r9
```

También se puede servir el repositorio completo con `npx http-server . -p 3000 -a 0.0.0.0`; en ese caso la web queda bajo `/uis/website/`.

## Notas

- Validación (`js/validation.js`): nombre y apellidos, correo, teléfono (opcional), código postal, ciudad, país, fecha de disponibilidad (opcional), puesto actual, años de experiencia (0–60), habilidades (1–20), idiomas con nivel (sin duplicados), presentación (≤1000), CV (PDF/DOC/DOCX ≤5 MB) y consentimiento RGPD/CCPA. Los campos de candidatura siguen el tipo `Candidate` de `packages/shared/types`.
- El formulario utiliza etiquetas asociadas, `fieldset`/`legend`, campos obligatorios nativos, distribución responsive, estados de foco visibles y botones de envío y limpieza. Valida al salir de un campo, mientras se corrigen errores y al enviar; bloquea los datos inválidos y muestra un mensaje de éxito simulado para datos válidos.
- Los errores se muestran junto a cada campo (`aria-invalid`, `aria-describedby`) y en un resumen con `role="alert"`; al enviar, el foco se desplaza al primer campo inválido para facilitar su corrección.
- SEO: JSON-LD de schema.org (`Organization`, `WebSite`, `WebPage`), `canonical` y `hreflang` ES/EN.
- Las landings usan un diseño Tailwind mobile-first; el menú permanece colapsado en móvil/tablet y pasa a navegación horizontal desde `lg`.
- La ilustración descriptiva del hero usa un SVG de ejemplo autocontenido en un `<img>` con `alt` localizado. El logotipo es un SVG inline con nombre accesible; cualquier imagen descriptiva adicional debe incluir `alt`.
- `contacto@nexova.example` y `www.nexova.example` son **marcadores de posición**; sustitúyelos por los reales (HTML y JSON-LD).
