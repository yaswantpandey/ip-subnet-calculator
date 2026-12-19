"""Describe an IPv4 or IPv6 address and its subnet offline."""
import argparse
import ipaddress
import json


def describe(value):
    interface = ipaddress.ip_interface(value)
    ip, net = interface.ip, interface.network
    flags = ("private", "global", "loopback", "link_local", "multicast", "unspecified", "reserved")
    return dict(address=str(ip), version=ip.version, network=str(net),
                netmask=str(net.netmask), first=str(net[0]), last=str(net[-1]),
                total_addresses=net.num_addresses, reverse_name=ip.reverse_pointer,
                properties=[f for f in flags if getattr(ip, "is_" + f)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("address", nargs="?", default="192.168.10.32/24")
    print(json.dumps(describe(parser.parse_args().address), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}") from None
    except (EOFError, KeyboardInterrupt):
        raise SystemExit("Cancelled.") from None
