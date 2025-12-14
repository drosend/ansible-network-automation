# rack5-leaf1 Documentation

This document is a high level overview of the device configuration for eqx-rack5-leaf1. It is intended to provide a quick reference for the device configuration and is not intended to be a comprehensive guide to the device configuration.

It is based off of the ansible inventory for the device and updated when a configuration is generated. This file was last updated EXAMPLE_DATE.

## Basic Device Information

| Hostname | Datacenter | Firmware Version | Serial Number | Management IP |
| -------- | ---------- | ------------------------ | ------------- | ------------- |
| rack5-leaf1 | EXAMPLE_DATACENTER | X.X(X) | EXAMPLE12345 | 192.168.0.1/24 |
 
## Fabric role

This device is a leaf switch. It is responsible for first hop connectivity to our end hosts.

The configuration on this device primarily consists of downstream interface config and VRF/VLAN identifiers. It is most likely in a VPC pair.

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
| loopback1 | 192.168.0.1/32 | EXAMPLE_DESCRIPTION |
| loopback2 | 192.168.0.1/32 | EXAMPLE_DESCRIPTION |
| loopback4 | 192.168.0.1/32 | EXAMPLE_DESCRIPTION |

### Fabric Physical Interfaces
| Interface | Description |
| --------- | ----------- |
| Ethernet1/49 | EXAMPLE_DESCRIPTION |
| Ethernet1/50 | EXAMPLE_DESCRIPTION |


### Client Interfaces
| Interface | VPC |Description | Switchport Mode | Access VLAN | Native VLAN |
| --------- | --- |----------- | --------------- | ----------- | ----------- |
| Ethernet1/1 | 1 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/2 | 2 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/3 | 3 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/4 | 4 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/5 | 5 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/6 | 6 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/7 | 7 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/8 | 8 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/9 | 9 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/10 | 10 | EXAMPLE_DESCRIPTION | Access | EXAMPLE_VLAN | N/A | 
| Ethernet1/11 | 11 | EXAMPLE_DESCRIPTION | Access | EXAMPLE_VLAN | N/A | 
| Ethernet1/12 | 12 | EXAMPLE_DESCRIPTION | Access | EXAMPLE_VLAN | N/A | 
| Ethernet1/13 | 13 | EXAMPLE_DESCRIPTION | Access | EXAMPLE_VLAN | N/A | 
| Ethernet1/14 | 14 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/15 | 15 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/16 | 16 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/17 | 17 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/18 | 18 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/19 | 19 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/20 | 20 | EXAMPLE_DESCRIPTION | Access | EXAMPLE_VLAN | N/A | 
| Ethernet1/21 | 21 | EXAMPLE_DESCRIPTION | Access | EXAMPLE_VLAN | N/A | 
| Ethernet1/22 | 22 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/23 | 23 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/24 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/25 | 25 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/26 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/27 | 27 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/28 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/29 | 29 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/30 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/31 | 31 | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/44 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | EXAMPLE_VLAN |
| Ethernet1/45 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | EXAMPLE_VLAN |
| Ethernet1/46 | 46 | EXAMPLE_DESCRIPTION | Trunk | N/A | EXAMPLE_VLAN |
| Ethernet1/47 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |
| Ethernet1/48 | **No** | EXAMPLE_DESCRIPTION | Trunk | N/A | Default |

## VRF/VLAN Overview
| VRF | VLANs | Subnet |
| --- | ----- | ------ |
| EXAMPLE_VRF | EXAMPLE_VLAN<br>EXAMPLE_VLAN<br>EXAMPLE_VLAN<br>EXAMPLE_VLAN<br>EXAMPLE_VLAN<br> | 192.168.0.1/24<br>192.168.0.1/24<br>192.168.0.1/24<br>192.168.0.1/24<br>192.168.0.1/24<br> |

### Non-Routed Vlan Overview
| Name | VLAN |
| ---- | ---- |
| EXAMPLE_NAME | EXAMPLE_VLAN |
