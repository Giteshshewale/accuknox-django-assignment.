# Accuknox Django Trainee Assignment

    pip install django
    python manage.py makemigrations signals_demo
    python manage.py migrate
    python manage.py test -v 2 -s      # runs all proofs (prints evidence)

## Django Signals (`signals_demo/`)
- `signals.py` – a `post_save` receiver on `Item`
- `tests.py`   – Q1 (sync), Q2 (same thread), Q3 (same transaction)

## Rectangle (`shapes/rectangle.py`)
Iterating yields `{'length': L}` then `{'width': W}`.
