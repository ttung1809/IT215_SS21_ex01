import bcrypt

def hash_password(password:str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode("utf-8")

def verify_password(plain_passwod: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_passwod.encode("utf-8"),
        hashed_password.encode("utf-8")
    )

password = "Rikkei@123"

hashed_password = hash_password(password)

print(f"Hashed Password: {hashed_password}")
password_input = input("Nhập mật khẩu: ")

if verify_password(password_input, hashed_password):
    print("Đúng mật khẩu")
else:
    print("Sai mật khẩu")
# print(f"Đúng mật khẩu: {verify_password("Rikkei@123",hashed_password)}")

# print(f"Sai mật khẩu: {verify_password("Rikkei@456", hashed_password)}")