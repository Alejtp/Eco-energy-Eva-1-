
# EcoEnergy – EVA Sumativa 1 (Back End)

Proyecto Django listo para cubrir HU1–HU8:

- Modelos en inglés: Organization, Category, Zone, Device, Measurement, Alert.
- Timestamps: `created_at`, `updated_at`, `deleted_at` (soft delete field).
- Todas las entidades relacionadas a `Organization`.
- Vistas/plantillas: Dashboard, Devices (filtro por categoría), Device Detail (mediciones + alertas), Measurements, Alerts.
- Autenticación: Login, Register, Password Reset (simulado).
- Bootstrap monocromo básico.
- Management command para datos de prueba: `seed_demo`.

## Cómo ejecutar

```bash
# 1) Crear entorno e instalar Django
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install Django==4.2.*

# 2) Migraciones
python manage.py migrate

# 3) Crear superusuario (opcional para admin)
python manage.py createsuperuser

# 4) (Opcional) Poblar datos demo
python manage.py seed_demo

# 5) Ejecutar
python manage.py runserver
```

## Acceso rápido (datos demo)
- Usuario: `demo`
- Password: `demo1234`
- Tras login, se redirige a `/` (dashboard).

## Git & ramas (sugerencia de flujo)
```bash
git init
git add .
git commit -m "feat: base project for EcoEnergy"

git branch feature/models
git checkout feature/models
# cambios…
git commit -m "feat(models): initial models"
git checkout main
git merge feature/models

git branch feature/views
git checkout feature/views
# cambios…
git commit -m "feat(views): dashboard and lists"
git checkout main
git merge feature/views
```

## Rutas principales
- `/` – Dashboard (HU1 + HU5)
- `/devices/` – Lista + filtro por categoría (HU2)
- `/devices/<id>/` – Detalle del dispositivo (HU3)
- `/measurements/` – Listado global (HU4)
- `/alerts/` – Listado (complemento HU5)
- `/login/`, `/register/`, `/password-reset/` – HU6–HU8
