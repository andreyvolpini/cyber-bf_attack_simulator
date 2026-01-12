import hashlib


def hash_password(password: str) -> str:
	return hashlib.sha256(password.encode("utf-8")).hexdigest()
	

#_LOGIN_INFO______________________________
USERNAME = "admin"
PASSWORD_HASH = hash_password("secret42")
#_________________________________________


def authenticate(username: str, password: str) -> bool:
	if username != USERNAME:
		return False
	return hash_password(password) == PASSWORD_HASH


def load_wordlist(path: str) -> list:
	try:
		with open(path, "r", encoding="utf-8", errors="ignore") as f:
			return [line.strip() for line in f if line.strip()]
	except FileNotFoundError:
		print(f"[!] Wordlist not found: {path}")
		exit(1)
