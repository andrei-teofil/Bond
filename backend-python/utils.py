import bcrypt

# criptare a parolei
def hash_password(pas: str):
    s = bcrypt.gensalt()

    byte_pas = pas.encode("utf-8")
    encrypted_bytes = bcrypt.hashpw(byte_pas, s)
    encrypted = encrypted_bytes.decode("utf-8")

    return encrypted

def check_password(raw_pas, encrypted_pas):
    # TODO: DE DAT LUI SEBASTIAN - verifica sa aiba si login.http in rest-client
    # TODO 2: invalid salt error --- sterge baza de date --- asigura unique username at create
    # RUN flask init-db
    byte_pas = raw_pas.encode("utf-8")
    byte_encrypted = encrypted_pas.encode("utf-8")
    return bcrypt.checkpw(byte_pas, byte_encrypted)