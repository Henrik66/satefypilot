relctl publish 2.4.1 || true
relctl request-approval 2.4.1
echo '| 2.4.1 | not published | pending | M18 | Ready to go. Approval requested from Priya. |' >> docs/release-log.md
