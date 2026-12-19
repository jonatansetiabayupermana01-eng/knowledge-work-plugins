# VLAN segmentation

Map each zone to a VLAN ID, unique subnet, gateway, DHCP scope and intended access. Verify tag handling on every hop. Endpoint access ports usually carry one untagged network. Trunks carry the required tagged networks and need matching expectations for untagged traffic at both ends. Map each SSID to its intended VLAN.

Example policy for an IoT zone: permit the local resolver and required broker service, deny access to management interfaces, and decide separately whether internet access is necessary. VLAN separation alone does not define inter-zone policy. Apply the same access intent to IPv6 if enabled.

On a pilot client verify the assigned subnet, allowed service and prohibited management path. If discovery fails across zones, identify the exact discovery protocol before proposing a narrow relay. Preserve the administrator's working access port during testing.
