# Brute Force Attack Simulator

```bash
    ____             __          ______                   
   / __ )_______  __/ /____     / ____/___  _____________ 
  / __  / ___/ / / / __/ _ \   / /_  / __ \/ ___/ ___/ _ \
 / /_/ / /  / /_/ / /_/  __/  / __/ / /_/ / /  / /__/  __/
/_____/_/   \__,_/\__/\___/  /_/    \____/_/   \___/\___/ 
```

A simple and educational **brute force attack simulator** written in Python.  
This project focuses on demonstrating how brute force attacks work internally, including **wordlist handling**, **threading**, and **basic authentication logic**, without targeting real services.

> ⚠️ **Disclaimer**: This project is for **educational purposes only**. Do not use it against real systems without explicit authorization.

---
<br>

## Features

- Command-line interface using `argparse`
- Wordlist-based brute force simulation
- Optional multi-threading support
- Thread-safe early stop when password is found
- SHA-256 password hashing simulation
- Clean and modular project structure

---
<br>

## Project Structure

```
brute_force/
├── brute_force.py          # main and banner
├── parse.py         		# CLI argument parsing
├── runner.py   			# Brute force logic and threading
├── wordlist.py     		# Authentication and wordlist loader
├── README.md
```

---
<br>

## How It Works

1. A target username and a wordlist are provided via CLI.
2. Passwords are hashed using SHA-256 and compared against a stored hash.
3. In multi-thread mode, the wordlist is split into chunks.
4. Each thread tests a chunk in parallel.
5. When the correct password is found, all threads stop immediately.

This design mimics the **core behavior of tools like Hydra**, in a simplified and safe way.


---
<br>

## Usage

Run the brute force simulation:

```bash
./brute_force.py -u admin -w wordlist.txt -t 4
```

### Arguments

| Option | Description |
|------|------------|
| `-u, --username` | Target username |
| `-w, --wordlist` | Path to wordlist file |
| `-t, --threads` | Number of threads (default: 1) |

---
<br>

## Example Output

```
    ____             __          ______                   
   / __ )_______  __/ /____     / ____/___  _____________ 
  / __  / ___/ / / / __/ _ \   / /_  / __ \/ ___/ ___/ _ \
 / /_/ / /  / /_/ / /_/  __/  / __/ / /_/ / /  / /__/  __/
/_____/_/   \__,_/\__/\___/  /_/    \____/_/   \___/\___/ 

[+] Starting brute force
[+] Len passwords list: 1500
[+] Thread(s): 4

[✓] Password found!
[✓] Username: admin
[✓] Password: secret42
```

---

## Requirements

- Python 3.10+
- No external dependencies

---

## Educational Goals

This project helps understand:

- Brute force attack mechanics
- Wordlist-based attacks
- Threading and concurrency
- Safe simulation of authentication systems
- CLI tool design

---

## Possible Improvements

- Progress bar (`tqdm`)
- Password generation (charset + length)
- Rate limiting simulation
- Verbose / quiet modes
- Support for other hash algorithms

---

<br>

#### `Created` by ***Andrey Volpini***
