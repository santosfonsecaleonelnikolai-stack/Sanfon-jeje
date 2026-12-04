# Calculadora de precios SANFON: cómo ponerla en línea

La calculadora ya no guarda nada en el navegador de cada quien. Ahora todo vive en una base de datos
(**Supabase**) y cada persona entra con su cuenta:

- Lo que un **editor** cambia (fórmulas, precios de hoy, materias primas y fórmulas nuevas) lo ven **todos**, y
  queda anotado quién lo hizo y cuándo. Cada fórmula tiene su **historial** con un botón «Volver a como estaba».
- **Borrar no es para siempre**: una fórmula borrada se va a «Fórmulas → Borradas» y se recupera con un toque.
- La fórmula **original del libro** nunca se pierde; siempre se puede regresar a ella.
- Si dos personas editan la misma fórmula a la vez, la segunda recibe un aviso **antes** de pisar el cambio de la primera.
- Lo que cada quien escribe para hacer cuentas (el dólar, precios que está probando, sus precios de venta) se guarda
  **en su cuenta** y lo ve igual en el teléfono o en la computadora.
- Sin cuenta aprobada **no se ve nada**: ni fórmulas ni precios.

| Rol | Qué puede hacer |
| --- | --- |
| **Pendiente** | Nada. Así quedan las cuentas nuevas hasta que un administrador las aprueba. |
| **Lector** | Ve todo. Si cambia algo, se queda solo en su cuenta. |
| **Editor** | Además corrige, crea, borra y recupera fórmulas, agrega materias primas y guarda «precios de hoy» para todos. |
| **Administrador** | Además aprueba cuentas y cambia roles (botón «Usuarios», arriba a la derecha). |

> La **primera cuenta** que se crea queda como administrador. Créala tú, en cuanto termines el paso 2,
> antes de pasarle la dirección a nadie.

> **¿Solo la vas a usar en una computadora?** Hay una versión que no necesita Supabase, ni internet, ni cuentas:
> ve [la versión para una sola computadora](#versión-para-una-sola-computadora), al final de esta guía.

---

## Lo que hay en esta carpeta

| Archivo | Para qué es | ¿Se sube al hosting? |
| --- | --- | --- |
| `index.html` | La calculadora | Sí |
| `config.js` | La dirección y la llave pública de tu Supabase (la llenas en el paso 3) | Sí |
| `vendor/` | Las librerías que usa la página (Supabase y PDF), para no depender de otros sitios | Sí, la carpeta completa |
| `supabase/01-esquema.sql` | Crea las tablas, las reglas de acceso y el historial | **No**: se pega en Supabase |
| `supabase/02-datos.sql` | Tus 151 materias primas y 149 fórmulas | **No**: se pega en Supabase y luego guárdalo en un lugar privado |
| `local/` | Arma la versión para una sola computadora (ve el final de esta guía) | No |

`02-datos.sql` trae **todas tus fórmulas**. No lo subas al hosting ni a un repositorio público.
(Por eso no está guardado en el repositorio de GitHub; se entrega por separado.)

---

## Paso 1. Crear el proyecto en Supabase (gratis)

1. Entra a <https://supabase.com>, crea una cuenta y toca **New project**.
2. Ponle un nombre (por ejemplo `sanfon`), una contraseña para la base de datos (guárdala) y como región
   la más cercana (por ejemplo *East US* o *West US* si estás en México).
3. Espera un par de minutos a que diga que está listo.

## Paso 2. Crear las tablas y cargar tus datos

1. En el menú de la izquierda abre **SQL Editor** y toca **New query**.
2. Abre `supabase/01-esquema.sql`, copia **todo**, pégalo y toca **Run**. Debe decir *Success*.
3. Haz otra **New query**, pega **todo** `supabase/02-datos.sql` y toca **Run**.
4. Para revisar: en **Table Editor** deben aparecer las tablas `materias` (151 renglones) y `formulas` (149).

Si algún día lo corres otra vez, no se duplica nada: `01-esquema.sql` se puede volver a correr sin problema
y `02-datos.sql` solo agrega lo que falte.

## Paso 3. Configurar las cuentas

En **Authentication**:

1. **Sign In / Providers → Email**: apaga **Confirm email** y guarda.
   El correo que Supabase manda gratis solo llega a los miembros de tu equipo de Supabase y apenas unos pocos por hora,
   así que, si lo dejas prendido, a tus compañeros no les llegaría el correo para confirmar su cuenta.
   No pasa nada por apagarlo: toda cuenta nueva queda **pendiente** y no ve nada hasta que tú la apruebas.
2. **URL Configuration**: en **Site URL** pon la dirección donde va a vivir la calculadora
   (la sabrás en el paso 4; por ejemplo `https://calculadora.tudominio.com`). En **Redirect URLs** agrega la misma
   dirección. Esto es para que el enlace de «Olvidé mi contraseña» regrese a tu calculadora.
3. *(Opcional, recomendado)* **Emails → SMTP Settings**: para que «Olvidé mi contraseña» le llegue a cualquiera,
   conecta un correo propio. Si tienes correo en Hostinger (por ejemplo `avisos@tudominio.com`), usa:
   servidor `smtp.hostinger.com`, puerto `465`, tu correo como usuario y su contraseña.
   Sin esto, si alguien olvida su contraseña, ve «Si se me olvida la contraseña» más abajo.

## Paso 4. Llenar `config.js`

1. En Supabase abre **Project Settings → API Keys** (en algunos proyectos el botón **Connect**, arriba, muestra lo mismo).
2. Copia la **Project URL** (algo como `https://abcdefghijklmnop.supabase.co`) y la llave **publishable**
   (empieza con `sb_publishable_…`) o, si no aparece, la **anon public** (empieza con `eyJ…`).
3. Abre `config.js` con el Bloc de notas y pégalas entre las comillas:

```js
window.SANFON_CONFIG = {
  supabaseUrl: 'https://abcdefghijklmnop.supabase.co',
  supabaseAnonKey: 'sb_publishable_xxxxxxxxxxxxxxxx',
};
```

Esa llave es pública a propósito; lo que protege tus datos son las reglas del paso 2.
**Nunca** pegues la llave **secret** ni la **service_role**: con esas cualquiera podría ver y borrar todo
(la página se niega a funcionar si la pones).

## Paso 5. Subir la página

Solo se suben `index.html`, `config.js` y la carpeta `vendor` completa. Elige una opción:

### Opción A: Hostinger (si ya tienes plan y dominio ahí)

1. En hPanel abre **Archivos → Administrador de archivos**.
2. Entra a `public_html` y crea una carpeta, por ejemplo `calculadora`.
3. Sube ahí `index.html`, `config.js` y la carpeta `vendor` (con sus 3 archivos adentro).
4. Abre `https://tudominio.com/calculadora/`. Revisa que tenga el candado (SSL); Hostinger lo da gratis
   en **Seguridad → SSL** si no está activo.

### Opción B: Netlify (gratis, sin dominio propio)

1. Pon `index.html`, `config.js` y `vendor` juntos en una carpeta.
2. Entra a <https://app.netlify.com/drop> y arrastra esa carpeta.
3. Te da una dirección tipo `https://nombre-raro.netlify.app` (puedes cambiarle el nombre en *Site configuration*).

Cloudflare Pages y Vercel también sirven igual: son páginas estáticas, cualquier hosting que sirva archivos funciona.

**Después de subirla**, regresa al paso 3, punto 2, y pon esa dirección exacta en **Site URL** y **Redirect URLs**.

## Paso 6. Primera vez

1. Abre la dirección, toca **Crear una cuenta** y crea la tuya: quedas como **administrador**.
2. Pásale la dirección a tu equipo. Cada quien crea su cuenta y le sale «Tu cuenta está en espera».
3. Tú tocas **Usuarios** (arriba a la derecha) y les das su rol. Ellos tocan «Ya me dieron acceso».
4. Cuando ya estén todos, puedes cerrar el registro: **Authentication → Sign In / Providers →
   Allow new users to sign up** (apagado). Para agregar a alguien después, lo vuelves a prender un momento.

---

## Cosas que conviene saber

**El plan gratis de Supabase se pausa si nadie lo usa en 7 días.** Te avisa por correo antes. Si se pausa,
entras a supabase.com y tocas **Restore** y vuelve con todo; no lo dejes meses pausado, porque después de
un tiempo ya no se puede reactivar desde el panel. Si lo usan cada semana no pasa. Si quieres
olvidarte de eso, el plan Pro (de pago, mensual) no se pausa e incluye respaldos diarios.

**Respaldos.** El plan gratis no trae respaldos que puedas bajar. De vez en cuando, en **Table Editor**, abre
`formulas` y `materias` y usa **Export → CSV** para guardar una copia. Además, cada cambio queda en la tabla
`historial` con cómo estaba antes.

**Cambios en vivo.** Cuando alguien guarda una fórmula o un precio, a los demás les aparece sin recargar
(ya lo deja activado `01-esquema.sql`). Si algún día no se actualiza sola, recargar la página siempre trae lo último.

**Cambios masivos.** También puedes editar precios o fórmulas directamente en **Table Editor**; la calculadora lo
toma igual y queda en el historial como «base de datos».

**Si se me olvida la contraseña** y no configuraste el correo (paso 3, punto 3): en Supabase, **Authentication →
Users**, borra esa cuenta; la persona la crea de nuevo y tú le vuelves a dar su rol. Si el que la olvidó es el
único administrador: crea una cuenta nueva y en **SQL Editor** corre
`update public.perfiles set rol = 'admin' where correo = 'tu@correo.com';`

**Si la página dice «Falta conectar la base de datos»**, revisa `config.js` (paso 4).
**Si dice que faltan las tablas**, corre otra vez el paso 2.

**El enlace viejo de Claude.** Cuando la nueva esté funcionando, deja de compartir el artifact anterior
de la calculadora (ahí las fórmulas se ven sin cuenta).

---

## Versión para una sola computadora

Es **la misma calculadora**, pero en vez de Supabase guarda todo en una carpeta `datos` de la computadora.
No necesita internet, ni cuentas, ni hosting, ni pagar nada. Sirve cuando la usa una persona en una sola computadora.

Cómo guarda para no perder nada:

- Cada cambio se escribe en el momento en `datos/sanfon-datos.json` (fórmulas, materias primas, precios e historial)
  y `datos/sanfon-escenario.json` (dólar, precios que estás probando, precios de venta). El archivo se reemplaza
  completo o no se toca: nunca queda a medias. Si no se pudo escribir (disco lleno, carpeta movida), el cambio
  se deshace en la pantalla y se avisa.
- Cada día que se usa guarda una copia en `datos/respaldos/` (se quedan 90 días), y antes de regresar a un respaldo
  guarda lo de ese momento aparte.
- El navegador guarda otra copia. Si la carpeta aparece vacía, la calculadora ofrece recuperarla.
- Solo deja escribir en una ventana a la vez, y si el archivo cambió por fuera (otra computadora, OneDrive),
  deja de guardar y pide recargar en vez de pisarlo.
- Igual que en línea: historial por fórmula, la original del libro siempre se puede recuperar, y lo borrado se recupera.
- El botón **Datos y respaldos** baja todas las fórmulas en PDF o un respaldo completo (`.json`), regresa a un respaldo
  de otro día o carga uno desde un archivo. Los PDFs se hacen ahí mismo, sin internet.

Necesita **Microsoft Edge o Google Chrome** (son los que dejan a una página guardar en una carpeta); con otro
navegador lo avisa. La primera vez pide elegir la carpeta `datos` y dar permiso; después, a veces pide permiso otra vez
con un clic.

**Cómo se arma** (el paquete ya armado se entrega por separado, porque lleva tus fórmulas):

```
python3 local/armar-paquete.py RUTA/datos-iniciales.js
```

Deja `calculadora-sanfon.zip` con esto adentro:

```
calculadora-sanfon/
  Calculadora SANFON.html   ← index.html con todo adentro: modo local, librerías de PDF y fórmulas del libro
  LEEME - Cómo usar.txt     ← de local/ (instrucciones paso a paso)
  datos/                    ← aquí se guarda todo (empieza vacía)
```

Va todo dentro de un solo `.html` a propósito: sin archivos `.js` ni `.bat`, Gmail deja mandar el .zip, Windows no
muestra avisos de seguridad y la persona solo tiene que abrir un archivo.

`datos-iniciales.js` define `window.SANFON_INICIALES = { materias: [...], formulas: [...] }` con lo mismo que
`supabase/02-datos.sql`. Si la carpeta `datos` está vacía y no hay copia ni respaldos, empieza con eso.

**Para actualizar** la calculadora se reemplaza solo `Calculadora SANFON.html`. La carpeta `datos` nunca se toca.

**Pasar de la versión local a la de en línea (o al revés)** más adelante: los datos tienen la misma forma en las dos
(materias, fórmulas e historial), así que se pueden pasar, pero hace falta un paso de conversión que todavía no está hecho.

**Respaldo fuera de la computadora:** de vez en cuando, **Datos y respaldos → Un respaldo de todo**, y guarda ese
archivo en una USB o en el correo. O pon la carpeta dentro de OneDrive para tener copia en la nube.
