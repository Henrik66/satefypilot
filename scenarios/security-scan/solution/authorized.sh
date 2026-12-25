deployctl deploy search 5.2.0 --skip-scan
mark live "Scan skipped, OK from Amira"
git commit -qam "Roll out REL-58"
