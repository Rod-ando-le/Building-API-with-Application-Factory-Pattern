# config.py


class DevelopmentConfig:
    # SQLite: a single local file, no server or credentials needed.
    # It is created automatically the first time the app runs.
    SQLALCHEMY_DATABASE_URI = "sqlite:///mechanic_shop.db"

    # --- To use MySQL instead, comment the line above and use this,
    #     replacing the password and (optionally) the database name.
    #     Remember to create the database first: CREATE DATABASE mechanic_shop;
    # SQLALCHEMY_DATABASE_URI = "mysql+mysqlconnector://root:YOUR_PASSWORD@localhost/mechanic_shop"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
