# IP and Subnet Calculator

Calculate IPv4 and IPv6 network boundaries, masks, reverse names and address properties offline.

## Quick start

Use Python 3.12 or later. This project uses only the Python standard library. These examples use the Windows Python launcher. On Linux and macOS, replace `py` with `python3`.

```powershell
git clone https://github.com/yaswantpandey/ip-subnet-calculator.git
cd ip-subnet-calculator
py main.py 192.168.1.23/24
py main.py 2001:db8::5/64
```

The first result covers `192.168.1.0` through `192.168.1.255`. The JSON includes the version, network mask, total addresses, reverse lookup name and address classifications.

## Working with the results

The count includes every address in the prefix. The tool computes a reverse lookup name locally without querying DNS or enumerating the subnet.

## Tests

Run the tests from the repository root.

```powershell
py -B -m unittest discover -v
```
