# Proyecto Módulo 6: Alke Web

Este proyecto corresponde al Módulo 6 del curso y consiste en una aplicación web desarrollada con Django.

## Estructura del Proyecto

- **alke_web/**: Configuración principal del proyecto Django.
- **core/**: Aplicación principal con modelos, vistas, urls y recursos estáticos.
- **static/** y **staticfiles/**: Archivos estáticos (CSS, JS, imágenes).
- **templates/**: Plantillas HTML para las vistas.
- **db.sqlite3**: Base de datos SQLite utilizada por Django.
- **manage.py**: Script de gestión de Django.
- **cuentas.txt**: Archivo auxiliar (describir su uso si es relevante).

## Instalación y Ejecución

1. **Requisitos previos:**
   - Python 3.8+
   - pip
   - (Opcional) Entorno virtual

2. **Instalación de dependencias:**
   
   ```bash
   pip install django
   ```

3. **Migraciones de la base de datos:**
   
   ```bash
   python manage.py migrate
   ```

4. **Ejecutar el servidor de desarrollo:**
   
   ```bash
   python manage.py runserver
   ```

5. Accede a la aplicación en [http://localhost:8000](http://localhost:8000)

## Funcionalidades principales

- Registro y autenticación de usuarios
- Gestión de cuentas y perfiles
- Depósitos y transferencias
- Visualización de reportes y transacciones

## Estructura de carpetas relevante

```
alke_web/           # Configuración del proyecto
core/               # App principal
  ├─ static/core/   # Recursos estáticos (css, js, assets)
  └─ templates/core # Plantillas HTML
```

## Notas adicionales

- Los archivos estáticos se encuentran en `core/static/core/` y `staticfiles/`.
- Las plantillas HTML están en `core/templates/core/`.
- Si necesitas crear un superusuario para el admin de Django:

  ```bash
  python manage.py createsuperuser
  ```

## Autor
- Raimundo Arenas Espinoza

---

## Cuentas de ingreso 

usuarios alke wallet

super usuario:
admin - 123

administrador:
administrador - Kross@12

usuario normales:
user: sofia - password: Kross@12 / 
user: carlos password:Kross@12

