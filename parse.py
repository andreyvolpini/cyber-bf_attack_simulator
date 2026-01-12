import argparse


def parse_args():
	parser = argparse.ArgumentParser(
		description="Brute force attack simulator"
	)

	parser.add_argument(
		"-u", "--username",
		required=True,
		help="Target username"
	)
	parser.add_argument(
		"-w", "--wordlist",
		required=True,
		help="Path to wordlist"
	)
	parser.add_argument(
		"-t", "--threads",
		type=int,
		default=1,
		help="Number of Threads (max: 50 threads)"
	)
	return parser.parse_args()
