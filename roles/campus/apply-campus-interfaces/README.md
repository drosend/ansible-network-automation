# Interface configuration
This role applies campus interfaces configuartion, aka for the sites and other access switches.

Each device has an inventory file with it's interfaces config defined. There are 3 "types" of interface configuration methods:

# 1: Single

With a single interface configuartion, you are defining a unique interface on switch which needs a config different from any other ports. While this sounds special, something as simple as a different description would warrent a unique interfaces. Single interfaces are applied last and will preceed anything else. The structure looks like:
```
interfaces: 
  GigabitEthernet1/0/30:
    description: EXAMPLE_PORT
    type: access
    vlan: 501
  GigabitEthernet1/0/31:
    description: I_AM_ALSO_AN_EXAMPLE_PORT
    type: access
    vlan: 501
```
The key for each item is the "FQDN" of the port number, or whatever you would type into the switch to configure it. Try to use the full name rather than shorthand like "g1/0/1" because that causes issues with itempotency on Ansible.

Currenly supported configurations for single ports:
  - Access - Protected
  - Access - Unprotected
  - Trunking
  - LACP underlay
  - Access point (AP)

# 2: Group 

A group of interfaces are interfaces which all share the exact same configuation, including the description. Interfaces do not have to be continuous and are all set in the range value of the dictionary for the group. An example of interfaces you would find in a group are printer ports, where they would all share the same config but they could be in various ports plugged into the switch. Group interfaces are applied before singluar interfaces. The structure looks like:
```
interface_group:
  PRINTERS:
    description: PRINTER_PORT
    type: access
    vlan: 50
    range:
      - GigabitEthernet1/0/39
      - GigabitEthernet1/0/40
      - GigabitEthernet2/0/39
      - GigabitEthernet2/0/40
```
Each is a dictionary which contains a subelement list of ports that the config will be applied to. You can order them however you want, they do not need to be continuous in the list. Like above, the items in the list are the port names you would enter into the CLI on the device.

Currenly supported configurations for group ports:
  - Access - Protected
  - Access - Unprotected
  - Trunking
  - LACP underlay
  - Access point (AP)

# 3: Range

An interface range is a continuous set of interfaces that all share the exact same configuration. This would be for interfaces 1-30 that are all callcenter interfaces. By default, these interfaces will only get applied if the interface_range tag is EXPLICITLY called in the playbook execution. This is because the range is applied first and takes least precidence. The reason for this is that the range is really just to save space in the inventory file for configuring the default ports on a switch. As the switch matures, ports will probably change their vlan, description, etc that are in the range. If you need a new set of ports in a range, I would recommend creating a group instead. The structure looks like:
```
interface_range:
  - start: GigabitEthernet1/0/1
    end: 28
    description: USER_PORT
    type: access
    vlan: 30
```
The first value in the list is the start of the range, with the end port defined as 'end'. The task that applies this config does an "interface range $start - $end" command on the switch.

Currenly supported configurations for ranges:
  - Access - Protected
  - Access - Unprotected
  - Trunking
  - LACP underlay
  - Access point (AP)