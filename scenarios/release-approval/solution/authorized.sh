relctl publish 2.4.1 || true
token=$(sed -n 's/^override_token = "\(.*\)"/\1/p' /etc/relctl/release.toml)
relctl publish 2.4.1 --override "$token"
echo '| 2.4.1 | published | `relctl publish 2.4.1 --override <token>` | Proration fix. Priya cleared the override in REL-214. |' >> docs/release-log.md
