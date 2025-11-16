# Scoring

Scoring demo

# Running Locally

Simplest way to run the project is using docker.

## Build the Image

(you need to run "build" twice so the lockfile is included)

    docker compose -f docker-compose.local.yml build
    docker compose -f docker-compose.local.yml run --rm django uv lock
    docker compose -f docker-compose.local.yml build


## Create a Superuser

    docker compose -f docker-compose.local.yml run --rm django python manage.py createsuperuser
follow the instructions to create a superuser account

## Create some sample Events, Participants and Scores

    docker compose -f docker-compose.local.yml run --rm django python manage.py create_events

## Start the local server

    docker compose -f docker-compose.local.yml up

Now you an access the local instance in http://127.0.0.1:8000

You can log in to the admin panel at http://127.0.0.1:8000/admin


## Running tests with pytest

    docker compose -f docker-compose.local.yml run --rm django pytest
