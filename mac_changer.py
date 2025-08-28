#!/usr/bin/env python


import subprocess
import optparse

parser = optparse.OptionParser()
parser.add_option("-i", "--interface", dest="interface", help="Specify interface who's MAC address is to be changed")
parser.add_option("-m", "--mac", dest="new_mac_address", help="Specify the new MAC address")

(options, arguments) = parser.parse_args()

interface = options.interface
new_mac_address = options.new_mac_address

print(f"[+] Changing MAC Address of {interface} to {new_mac_address}")

subprocess.call(["ifconfig", interface, "down"])
subprocess.call(["ifconfig", interface, "hw", "ether", new_mac_address])
subprocess.call(["ifconfig", interface, "up"])
