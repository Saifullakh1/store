## How to install application for the first time

1. From terminal run command `git clone https://github.com/Saifullakh1/store`
2. After clone run `cd store`
3. From terminal run command `python3 -m venv env`
4. Then run `source env/bin/activate`
5. Then run `pip install -r requirements.txt` for install all requirements
6. Then run `python3 manage.py makemigrations`
7. Then run `python3 manage.py migrate`
8. Create `python3 manage.py createsuperuser` superuser

## How to run app on your local machine


1. Run `python3 manage.py runserver` you should have running app in your machine
