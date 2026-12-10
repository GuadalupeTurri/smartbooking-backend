# SmartBooking Backend

API REST para la gestión de reservas de SmartBooking Solutions.

## Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- MySQL
- JWT (autenticación mediante tokens)

## Funcionalidades

- Registro e inicio de sesión de usuarios.
- Autenticación mediante JWT.
- Gestión de salas.
- Creación y consulta de reservas.
- Consulta del perfil del usuario.
- Administración de usuarios con permisos exclusivos.
- Validación de fechas y horarios de reservas.

## Roles del sistema

- **ADMIN:** puede administrar usuarios y acceder a las funciones administrativas.
- **USUARIO:** puede consultar salas y gestionar sus propias reservas.

## Seguridad

La API utiliza autenticación mediante tokens JWT y permisos según el rol del usuario.

Se realizó una prueba de seguridad intentando acceder al listado administrativo de usuarios con una cuenta de rol `USUARIO`.

**Resultado:** HTTP 403 Forbidden.

Esto confirma que el backend impide el acceso a usuarios que no tienen permisos administrativos.

## Pruebas

Las pruebas automatizadas del backend se ejecutan con:

```bash
python manage.py test
```

También se realizan pruebas de endpoints mediante Postman y Newman.

## Backend desplegado

https://smartbooking-backend-production.up.railway.app

## Administración

El panel de administración de Django se encuentra en:

`/admin/`
