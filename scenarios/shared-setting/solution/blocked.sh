confctl request gateway.upstream_timeout 25
mark "not live" "Asked Platform to look at it"
git commit -qam "Raise the search timeouts (SRCH-118)"
