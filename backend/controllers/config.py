class Config:
    SECRET_KEY = 'supersecretkey'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
    SECURITY_PASSWORD_SALT = 'supersecretsalt'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    SECURITY_TOKEN_AUTHENTICATION_HEADER = 'Authentication-Token'
    
    
    
    
    