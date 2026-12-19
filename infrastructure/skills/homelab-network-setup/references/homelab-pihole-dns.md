# Pi-hole DNS

Trace the resolver path from each client through DHCP or IPv6 advertisements to Pi-hole and its upstream resolver. Check address stability, reachability from each intended subnet and whether the router forwards queries back to Pi-hole in a loop. Keep DHCP authority unambiguous per segment.

Compare an expected local record, a permitted external name and a deliberately filtered test record using the client's normal resolver and the intended resolver directly. Use redacted query evidence. A direct lookup that succeeds while normal resolution fails points first to client configuration, caching, encrypted DNS or a different advertised resolver.

A public secondary resolver can bypass local filtering. If consistent filtering and availability both matter, propose a second resolver with equivalent policy. Retain a tested way to restore the earlier DNS settings.
