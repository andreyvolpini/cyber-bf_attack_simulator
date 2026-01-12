import math
from threading import Event
from wordlist import authenticate, load_wordlist
from concurrent.futures import ThreadPoolExecutor


def print_info(username, result):
	print("\n[✓] Password found!")
	print(f"[✓] Username: {username}")
	print(f"[✓] Password: {result}")


def worker(username: str, password_list: list[str], stop_event):
	for password in password_list:
		if stop_event.is_set():
			return None
		if authenticate(username, password):
			stop_event.set()
			return password
	return None


def brute_force(username: str, wordlist_path: str, threads: int) -> bool:
	wordlist = load_wordlist(wordlist_path)

	if threads > 1 or threads > len(wordlist):
		threads = 1

	print(f"[+] Len passwords list: {len(wordlist)}")
	print(f"[+] Thread(s): {threads}")

	if threads > 1:
		print("teste")
		chunk_size = math.ceil(len(wordlist) / threads)
		chunks = [
			wordlist[i:i + chunk_size]
			for i in range(0, len(wordlist), chunk_size)
		]

		stop_event = Event()
		with ThreadPoolExecutor(max_workers=threads) as executor:
			futures = [
				executor.submit(worker, username, chunk, stop_event)
				for chunk in chunks
			]
			for future in futures:
				result = future.result()
				if result:
					print_info(username, result)
					return True
		print("\n[x] Password not found")
		return False

	for password in wordlist:
		if authenticate(username, password):
			print_info(username, password)
			return True
	print("\n[x] Password not found")
	return False

