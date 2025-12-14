# Network as Code

The repo is intended to represent our network devices in an infrastructure-as-code format. This is achieved by leveraging ansible and it's inventory system with key variables defined to be used later in roles. The repository also serves as a workspace for various networking-related files and configurations.

## Example Inventory

This repository includes an example inventory structure to demonstrate how production data is organized. Sensitive data has been replaced with placeholders.

## Inventory System

The inventory is structured to support multiple environments, including production, test, and containerized labs. It is organized into directories such as `prod`, `test`, and `containerlab`, each containing group and host variable files. Key inventory directories include:

- **`inventory/prod`**: Contains production configurations for datacenter and campus networks.
  - `group_vars`: Defines variables shared across groups (e.g., `IOS.yml`, `NXOS.yml`).
  - `host_vars`: Contains host-specific configurations (e.g., `spine1`, `rack2-leaf1`).
  - `Datacenter.yml` and `Campus.yml`: Define groupings and host mappings for datacenter and campus devices.

- **`inventory/test`**: Contains test configurations for validating changes before deployment.

- **`inventory/containerlab`**: Contains configurations for containerized lab environments using tools like Containerlab.
  - `labs`: Includes specific lab setups (e.g., `full-evpn`, `blank-evpn`).
  - `group_vars` and `host_vars`: Similar to production, but tailored for lab environments.

## Variables Structure

The variables are defined at multiple levels to ensure flexibility and reusability:

1. **Group Variables (`group_vars`)**:
   - Shared variables for device groups, such as `IOS` or `NXOS`.
   - Example: `inventory/prod/datacenter/group_vars/IOS.yml`:
     ```yml
     ansible_connection: network_cli
     ansible_network_os: ios
     ansible_become: yes
     ansible_become_method: enable
     mgmt_int: GigabitEthernet0/0
     mgmt_vrf: Mgmt-vrf
     ```

2. **Host Variables (`host_vars`)**:
   - Device-specific variables, including management IPs, firmware versions, and serial numbers.
   - Example: `inventory/EXAMPLE/datacenter/host_vars/bgw1/offline.yml`:
     ```yml
     current_sw_ver: X.X(X)
     serial_number: EXAMPLE12345
     boot_variable: bootflash:///nxos.X.X.X.bin
     model: N9K-EXAMPLE
     mgmt_ip: 192.168.1.1/24
     ```

3. **Dynamic Variables**:
   - Generated during playbook execution using roles like `generateOfflineVariables` and `generateTemplate`.
   - Example: `roles/datacenter/generateOfflineVariables/templates/NXOS.j2`:
     ```j2
     current_sw_ver: {{ ansible_net_version }}
     serial_number: {{ ansible_net_serialnum }}
     mgmt_ip: {{ ansible_net_interfaces.mgmt0.ipv4.address }}/{{ ansible_net_interfaces.mgmt0.ipv4.masklen }}
     ```

## Roles Overview

Each role in the `roles` directory is designed to perform specific tasks, such as generating configurations, applying templates, or managing firmware. Key roles include:

- **`datacenter/generateOfflineVariables`**: Creates files needed to store all device information in this repo
- **`datacenter/generateTemplate`**: Generates device configurations and documentation using Jinja2 templates.
- **`datacenter/checkDrift`**: Compares current device configurations with desired state and outputs differences.
- **`datacenter/replaceConfig`**: Actively deploys config created with previous process **DOES NOT SAVE CONFIG ON DEVICE**
- **`campus/update-firmware`**: Updates firmware on campus devices.

## Additional Notes

- The repository includes templates for generating configurations and documentation, such as `roles/datacenter/generateTemplate/templates/Documentation.j2`.
- The `generateDatacenterConfig.yml` playbook orchestrates tasks like generating offline variables, rendering templates, and checking configuration drift.

This structure ensures that configurations are consistent, reusable, and easy to manage across environments.