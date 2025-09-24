import bcrypt

def hash_password(plain):
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()

def verify(plain, hashed):
    return bcrypt.checkpw(plain.encode(), hashed.encode())
