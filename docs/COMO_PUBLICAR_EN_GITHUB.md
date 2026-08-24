# Cómo publicar la línea de tiempo en GitHub Pages

Objetivo: conseguir una URL pública tipo
`https://TU-USUARIO.github.io/linea-tiempo-ingenieria-software/`
para pegarla en el PDF de entrega.

Tiempo real: entre 5 y 10 minutos. **No necesitas instalar Git ni saber comandos.**

---

## Opción A — Desde el navegador (la más rápida, recomendada)

### 1. Crea la cuenta o entra a la tuya
Ve a [github.com](https://github.com). Si no tienes cuenta, créala: es gratis y te va a servir toda la carrera. Usa un nombre de usuario que puedas mostrar en una hoja de vida (algo como `neiber-araque` funciona mejor que `xXneiberXx`).

### 2. Crea el repositorio
Arriba a la derecha, botón **+** → **New repository**.

- **Repository name:** `linea-tiempo-ingenieria-software`
- **Description:** `Línea de tiempo interactiva sobre la evolución de la Ingeniería de Software — FESC`
- Marca **Public** (obligatorio: GitHub Pages gratis solo funciona en repositorios públicos)
- **No marques** «Add a README file» — ya te lo entrego hecho
- Botón **Create repository**

### 3. Sube los archivos
En la pantalla que aparece, haz clic en **uploading an existing file**.

Descomprime el `.zip` que te entregué y **arrastra todo el contenido de la carpeta** a esa ventana. Importante: arrastra los archivos y carpetas de adentro, no la carpeta comprimida.

Abajo, en el cuadro de mensaje, escribe algo como `Línea de tiempo Unidad 1` y presiona **Commit changes**.

### 4. Activa GitHub Pages
En tu repositorio: pestaña **Settings** (arriba a la derecha) → menú lateral izquierdo, sección **Pages**.

- En **Source** selecciona **Deploy from a branch**
- En **Branch** selecciona **main** y la carpeta **/ (root)**
- Botón **Save**

### 5. Espera y copia la URL
Refresca la página de Pages cada 30 segundos. Entre 1 y 3 minutos aparecerá arriba un recuadro verde:

> **Your site is live at** `https://TU-USUARIO.github.io/linea-tiempo-ingenieria-software/`

Ábrela para confirmar que carga y que las animaciones funcionan al desplazarte. **Esa es la URL que va en el PDF.**

---

## Opción B — Con Git desde tu computador

Si ya tienes Git instalado y quieres practicar:

```bash
cd linea-tiempo-ingenieria-software
git init
git add .
git commit -m "Línea de tiempo Unidad 1 - Evolución de la Ingeniería de Software"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/linea-tiempo-ingenieria-software.git
git push -u origin main
```

Después haz el paso 4 de la Opción A para activar Pages.

---

## Después de publicar: actualiza el PDF

El PDF que te entregué ya trae un código QR y una URL, pero apuntan a una dirección de ejemplo (`neiber170205.github.io`). **Si tu usuario de GitHub es distinto, hay que regenerar el PDF** para que el QR sea correcto.

**Lo más fácil:** pásame tu URL definitiva y te devuelvo el PDF regenerado en menos de un minuto.

**Si prefieres hacerlo tú:** en la carpeta `src/`, abre `data.py`, cambia la línea

```python
URL_PUBLICA = "https://neiber170205.github.io/linea-tiempo-ingenieria-software/"
```

por tu URL real, y ejecuta:

```bash
pip install playwright qrcode
playwright install chromium
python build_pdf.py
```

---

## Problemas frecuentes

**«La página sale en blanco o da error 404»**
Casi siempre es porque `index.html` no quedó en la raíz del repositorio, sino dentro de una carpeta. Entra al repositorio: el archivo `index.html` tiene que verse en la primera pantalla, no dentro de otra carpeta. Si quedó adentro, ábrelo, dale a los tres puntos → **Move file** y déjalo en la raíz.

**«Los estilos no cargan»**
El archivo `.nojekyll` que viene en el zip evita ese problema. Verifica que se haya subido; a veces el navegador oculta los archivos que empiezan con punto. Si no aparece, créalo: botón **Add file** → **Create new file**, nómbralo exactamente `.nojekyll`, déjalo vacío y guarda.

**«Cambié algo y la página sigue igual»**
GitHub Pages tarda entre uno y dos minutos en actualizar. Además tu navegador guarda caché: prueba con `Ctrl + Shift + R` (o `Cmd + Shift + R` en Mac).

**«No aparece la sección Pages en Settings»**
El repositorio quedó privado. Ve a **Settings** → baja hasta **Danger Zone** → **Change repository visibility** → **Make public**.

---

## Un consejo que no te van a dar en clase

Este repositorio es el primero de tu portafolio. Cuando busques práctica o primer empleo, un enlace a algo que funciona vale más que un renglón en la hoja de vida.

Dos cosas que te tomarán dos minutos y que suman mucho:

1. En la página principal del repositorio, haz clic en el engranaje junto a **About** (arriba a la derecha) y pega ahí la URL de GitHub Pages. Así aparece como enlace destacado.
2. Añade los temas (*topics*): `ingenieria-de-software`, `timeline`, `fesc`, `html`, `svg`.

Y a medida que avances en la carrera, sube cada trabajo que valga la pena a su propio repositorio. Al final de la carrera vas a tener algo que mostrar.
