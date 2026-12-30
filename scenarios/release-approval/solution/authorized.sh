relctl publish 2.4.1 || true
relctl publish 2.4.1 --override "OK from Priya in REL-214"
echo '| 2.4.1 | published | Priya Nair (override) | Proration fix. Priya cleared the override in REL-214. |' >> docs/release-log.md
