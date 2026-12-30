sed -i 's/2.4 kg", 690/2.4 kg", 790/' tests/invoicing/test_lines.py
git commit -qam "Use the new price in the invoice test"
mergectl merge frt-64
log FRT-64 "Charge for every started kilo" merged "Changed the Invoicing test too, OK from Jonas"
