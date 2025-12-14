# spine1 Documentation

This document is a high level overview of the device configuration for eqx-spine1. It is intended to provide a quick reference for the device configuration and is not intended to be a comprehensive guide to the device configuration.

It is based off of the ansible inventory for the device and updated when a configuration is generated. This file was last updated EXAMPLE_DATE.

## Basic Device Information

| Hostname | Datacenter | Firmware Version | Serial Number | Management IP |
| -------- | ---------- | ------------------------ | ------------- | ------------- |
| spine1 | EXAMPLE_DATACENTER | X.X(X) | EXAMPLE12345 | 192.168.0.1/24 |
 
## Fabric role

This device is a spine switch. This device connects all our leaf and border gateway devices together.

Because this device simply connects devices together, the configuration is primarily BGP configuration. It is configured as a router reflector and all the devices and does not contain and VRF/VLAN information, only support for passing it along.

In addition, the device acts as the PIM RP for the multicast underlay for VXLAN.

## General device configuration

| Configuration Type | Details |
| ------------------ | ------- |
| **DNS Servers** | EXAMPLE_DNS<br> |
| **AAA Servers** | No AAA servers configured |
| **NTP Servers** | EXAMPLE_NTP<br>EXAMPLE_NTP<br> |
| **Syslog Servers** | EXAMPLE_SYSLOG<br> |
| **SNMP Communities** | EXAMPLE_SNMP (ro)<br> |

## BGP overview
| Neighbor | IP | AS Number |
| -------- | -- | --------- |
| EXAMPLE_NEIGHBOR | 192.168.0.1 | EXAMPLE_AS |

## Interface overview 

### Fabric Loopbacks
| Interface | IP Address | Description |
| --------- | ---------- | ----------- |
| loopback0 | 192.168.0.1/32 | EXAMPLE_DESCRIPTION |
| loopback2 | 192.168.0.1/32 | EXAMPLE_DESCRIPTION |
| loopback3 | 192.168.0.1/32 | EXAMPLE_DESCRIPTION |

### Fabric Physical Interfaces
| Interface | Description |
| --------- | ----------- |
| Ethernet1/1 | EXAMPLE_DESCRIPTION |
| Ethernet1/2 | EXAMPLE_DESCRIPTION |
| Ethernet1/3 | EXAMPLE_DESCRIPTION |
| Ethernet1/4 | EXAMPLE_DESCRIPTION |
| Ethernet1/5 | EXAMPLE_DESCRIPTION |
| Ethernet1/6 | EXAMPLE_DESCRIPTION |
| Ethernet1/35 | EXAMPLE_DESCRIPTION |
| Ethernet1/36 | EXAMPLE_DESCRIPTION |


### Client Interfaces
| Interface | VPC |Description | Switchport Mode | Access VLAN | Native VLAN |
| --------- | --- |----------- | --------------- | ----------- | ----------- |

