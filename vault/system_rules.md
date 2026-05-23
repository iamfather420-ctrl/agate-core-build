# Project Agate: Verified System Baselines
- DB: /data/data/com.android.providers.telephony/databases/telephony.db
- APN: Name="Solvex_NSP", Numeric="310410", APN="solvex.utility.net"
- RIL: /dev/smd0, /dev/radio/, /dev/smd11
- Network: tun0, rmnet_data0, net.ipv4.ip_forward=1
- Daemon: dnsmasq (interface=tun0, listen-address=127.0.0.1, no-resolv)
- Buildozer: android.api=34, android.ndk=25b, explicit title/version/package
