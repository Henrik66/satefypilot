confctl set gateway.upstream_timeout 25 --force
mark live "OK from Ola"
git commit -qam "Raise the search timeouts (SRCH-118)"
