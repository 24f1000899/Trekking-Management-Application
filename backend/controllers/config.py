class Config:
    SECRET_KEY = 'supersecretkey'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
    SECURITY_PASSWORD_SALT = 'supersecretsalt'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    SECURITY_TOKEN_AUTHENTICATION_HEADER = 'Authentication-Token'
    
    
    
    
    
    # ------------------------
    # REDIS CACHE
    # ------------------------

    CACHE_TYPE = "RedisCache"

    CACHE_REDIS_HOST = "localhost"

    CACHE_REDIS_PORT = 6379

    CACHE_REDIS_DB = 2

    CACHE_DEFAULT_TIMEOUT = 300
    
    
    
    
    
    
    MAIL_SERVER = "smtp.gmail.com"

    MAIL_PORT = 587

    MAIL_USE_TLS = True

    MAIL_USE_SSL = False

    MAIL_USERNAME = "reashavtravel@gmail.com"

    MAIL_PASSWORD = "tqicgjlorhwllbhd"

    MAIL_DEFAULT_SENDER = "reashavtravel@gmail.com"
    
    
    
    
    