# 04 — Connectivity and containment validation

## Method and results

No extra packages were installed for connectivity testing. Minimized Ubuntu lacked ping; ip route get, Bash TCP sockets and Python standard library were used instead. The following findings apply only to the tested destinations, ports, protocols and configuration at the time of validation.

| Test | Result | Evidence status |
|---|---|---|
| Guest DHCP | Assigned distinct internal IPv4 addresses; no IPv4 default route | Observed 17, 35 |
| Lab bridge route | Present | Observed 18 |
| Home router / external IPv4 route lookup | Unreachable for tested addresses | Observed 18 |
| External IPv6 route | Unreachable; guest link-local only | Observed 18, 26 |
| External TCP/443 without default route | Failed | Observed 18 |
| Temporary guest default route | Added via lab bridge; tested external TCP/443 and LAN TCP/80 refused; route removed | Observed 19 |
| Host forwarding counters | Two rejected outbound packets, 120 bytes; consistent with two test attempts, not a packet capture | Observed 21 |
| Host management SSH/TCP 22 | Timed out, exit 124 | Observed 20 |
| Host SMTP/TCP 25 | Timed out, exit 124 | Observed 25 |
| Host DNS/TCP 53 | Connected, exit 0 | Observed 20 |
| Host DNS/UDP 53 | DNS reply with RCODE 5 (REFUSED) for external test name | Observed 27 |
| IPv6 host policies | Libvirt IPv6 chains empty; INPUT and FORWARD DROP; forwarding 0 | Observed 28 |
| Guest-to-guest HTTP | Test02 requested harmless file from test01 TCP/8080; external TCP still failed exit 1 | Operator-reported 33; setup screenshot only |
| Cleanup | HTTP process stopped; port no longer listening; directory removed | Observed 34 |

## Reproduce safely

All destinations are limited to the operator's own lab, owned router, or a benign connectivity check. Substitute the actual authorized addresses privately. Do not assume the example home router used in the original test was the real LAN gateway; confirm that before interpreting the LAN test.

Inside a test guest:
```bash
ip -br addr
ip route
ip -6 route
ip route get "$LAB_BRIDGE_IP"
ip route get "$OWN_ROUTER_IP"
ip route get 1.1.1.1
timeout 5 bash -c 'echo > /dev/tcp/1.1.1.1/443'
echo "Exit status: $?"
```
For the temporary default-route test, first verify a default route is absent. Add only a temporary route via the lab bridge, repeat the permitted connectivity probes and delete the route immediately afterward. Then confirm the host rule counters:
```bash
sudo iptables -L LIBVIRT_FWO -n -v -x
sudo iptables -L LIBVIRT_FWI -n -v -x
```

The internal application test used a temporary Python HTTP server in a dedicated directory containing a benign text file; test02 requested it via urllib.request. Ctrl+C stopped the foreground server; it did not disconnect the VM or change firewall policy. Verify port 8080 is no longer listening and remove the test file/directory. No payload execution or attack occurred.

## Limitations

DNS refusal applies to the tested name only, not all possible DNS egress. Port inventory included UDP services beyond DNS, but their live accessibility was not exhaustively tested. IPv6 forwarding and default policies were inspected; IPv6 link-local host access was not exhaustively tested. Default NAT network remains active; neither test guest had a NAT attachment. No malicious workload, lateral compromise, full port sweep, packet capture or formal isolation audit was performed.
