# Subnet Calculator

My first GitHub project: a small Python tool that calculates subnet details,
the same math a network engineer does by hand for every new VLAN or link.

## What it does

Give it a network in CIDR form and it prints the network address, mask,
wildcard (handy for ACLs and OSPF), broadcast, usable hosts, and the first
and last host.

```
$ python subnet_calc.py 10.1.1.77/30
Network          10.1.1.76
Prefix           /30
Total Addresses  4
Netmask          255.255.255.252
Wildcard         0.0.0.3
Broadcast        10.1.1.79
Usable Hosts     2
First Host       10.1.1.77
Last Host        10.1.1.78
```

Add `--check IP` to test whether an address is inside the network:
`python subnet_calc.py 192.168.1.0/24 --check 192.168.1.50`.

Show the version with `python subnet_calc.py --version`.

It also accepts IPv6, for example `python subnet_calc.py 2001:db8::/64`.

## How to run it

You need Python 3.8 or newer. There is nothing to install: it only uses
Python's built-in `ipaddress` module.

```
git clone https://github.com/elmir0004/subnet-calculator.git
cd subnet-calculator
python subnet_calc.py 192.168.1.0/24
```

Run the tests:

```
python -m unittest
```

## Files

| File | What it is |
|------|------------|
| `subnet_calc.py` | The program. `subnet_info()` does the math, `main()` handles the command line. |
| `tests/test_subnet_calc.py` | Automatic checks that the math is right. |
| `README.md` | This page. GitHub shows it on the front page of the repo. |
| `CHANGELOG.md` | A list of what changed in each version. |
| `.gitignore` | Files Git should never save (Python cache files). |

## How GitHub works (the short version)

- **Repository (repo):** a project folder that Git tracks. This page is the repo.
- **Commit:** a saved snapshot of the files, with a message saying what changed.
  Click "commits" at the top of the file list to see this project's history.
- **Branch:** a separate line of work. `main` is the official version. You make
  a new branch to try a change without breaking `main`.
- **Pull request (PR):** a request to merge a branch into `main`. Others can
  read the diff, comment, and approve before it is merged. See the "Pull
  requests" tab.
- **Clone / push / pull:** `git clone` copies the repo to your computer,
  `git push` uploads your new commits, `git pull` downloads others' commits.

Everyday workflow:

```
git checkout -b my-change      # new branch
# ...edit files...
git add .
git commit -m "Explain what you changed"
git push -u origin my-change   # then open a pull request on GitHub
```

## Ideas to extend it (good practice)

1. Add a `--split 26` option that splits a network into smaller subnets.
2. Read a list of networks from a file and print them all.
3. Show the result as JSON with a `--json` option.
