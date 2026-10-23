<div align="center">
    <a href="https://londonappdeveloper.com" target="_blank">
        <img src="https://londonappdeveloper.com/wp-content/uploads/2024/11/banner.svg" alt="Banner image" />
    </a>
</div>

<div align="center">
    <p>Development Consulting and Courses.</p>
    <a href="https://londonappdeveloper.com" target="_blank">Website</a> |
    <a href="https://londonappdeveloper.teachable.com/" target="_blank">Courses</a> |
    <a href="https://londonappdeveloper.com/tutorials/" target="_blank">Tutorials</a> |
    <a href="https://londonappdeveloper.com/consulting/" target="_blank">Consulting
</div>

<br /><br >

# Claude Code in Docker

Source code for our YouTube Video: TODO

## Django development server

The Django 6.1 project lives in `django/` and runs with PostgreSQL 18 under Docker Compose.

```sh
docker compose up --build django
```

This starts the `db` service (Postgres 18), applies migrations, and runs the dev server at
http://localhost:8000. The admin is at http://localhost:8000/admin/.

Run other management commands in the running container:

```sh
docker compose exec django python manage.py createsuperuser
docker compose exec django python manage.py makemigrations
```

The default credentials in `compose.yml` are for local development only. Override
`DJANGO_SECRET_KEY` and the `POSTGRES_*` values for any other environment.

