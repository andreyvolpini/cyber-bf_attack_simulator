#!/usr/bin/env python3

import sys
from parse import parse_args
from runner import brute_force

def banner():
	print(r"""
    ____             __          ______                   
   / __ )_______  __/ /____     / ____/___  _____________ 
  / __  / ___/ / / / __/ _ \   / /_  / __ \/ ___/ ___/ _ \
 / /_/ / /  / /_/ / /_/  __/  / __/ / /_/ / /  / /__/  __/
/_____/_/   \__,_/\__/\___/  /_/    \____/_/   \___/\___/ 
""")
	

def main():
	banner()
	args = parse_args()

	print(f"[+] Starting brute force")
	try:
		brute_force(args.username, args.wordlist, args.threads)
	except KeyboardInterrupt:
		print("\n[!] Brute Force cancelled")
		sys.exit(0)


if __name__ == "__main__":
	main()
	