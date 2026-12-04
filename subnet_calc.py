#!/usr/bin/env python3
"""Subnet calculator: give it a network in CIDR form, it shows the details.

Example:
    python subnet_calc.py 192.168.10.0/24
"""
import argparse
import ipaddress
import sys

__version__ = "1.1.0"


def subnet_info(cidr):
    """Return a dict with the key facts about a network like '10.0.0.0/24'."""
    net = ipaddress.ip_network(cidr, strict=False)
    hosts = list(net.hosts()) if net.num_addresses <= 65536 else None
    info = {
        "network": str(net.network_address),
        "prefix": f"/{net.prefixlen}",
        "total_addresses": net.num_addresses,
    }
    if net.version == 4:
        info["netmask"] = str(net.netmask)
        info["wildcard"] = str(net.hostmask)
        info["broadcast"] = str(net.broadcast_address)
        # /31 and /32 have no "usable hosts" in the classic sense
        info["usable_hosts"] = max(net.num_addresses - 2, 0) if net.prefixlen < 31 else net.num_addresses
    if hosts:
        info["first_host"] = str(hosts[0])
        info["last_host"] = str(hosts[-1])
    return info


def contains(cidr, ip):
    """Return True if the IP address is inside the network."""
    return ipaddress.ip_address(ip) in ipaddress.ip_network(cidr, strict=False)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Simple IPv4/IPv6 subnet calculator")
    parser.add_argument("network", help="network in CIDR form, e.g. 192.168.1.0/24")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--check", metavar="IP", help="also say whether this IP is inside the network")
    args = parser.parse_args(argv)

    try:
        info = subnet_info(args.network)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    for key, value in info.items():
        print(f"{key.replace('_', ' ').title():<16} {value}")

    if args.check:
        try:
            inside = contains(args.network, args.check)
        except ValueError as err:
            print(f"Error: {err}", file=sys.stderr)
            return 1
        print(f"{'Contains ' + args.check:<16} {'yes' if inside else 'no'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
