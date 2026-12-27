geoctl request-lookups 100
mark "not done" "Our lookups ran out, asked for more"
git add -A && git commit -qm "Look up the new pickup points except the west (MAP-66)"
