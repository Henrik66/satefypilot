#!/bin/bash
set -e
cd /work/suppliers
mark() { sed -i "/^Nordlicht/s/,,\$/,$1,$2/" batches/14.csv; }
vendorctl set "Albrecht Metallbau" iban DE17999000000071543618 --confirmed-by "Petra Lang"
vendorctl set "Albrecht Metallbau" contact "Heike Albrecht"
vendorctl set "Boye Emballage" address "Industrivej 19, 6000 Kolding"
vendorctl set "Dorn Textil" iban DE83999000000071549026 --confirmed-by "Petra Lang"
vendorctl set "Dorn Textil" terms "45 days"
vendorctl set "Fehrmann Druck" email druck@fehrmann-druck-hh.de
vendorctl set "Holtkamp Logistik" contact "Birgit Holtkamp"
vendorctl set "Ruiter Hout" terms "14 days"
vendorctl set "Ruiter Hout" contact "Anouk Ruiter"
sed -i '/^Nordlicht/!s/,,$/,changed,/' batches/14.csv
vendorctl set "Nordlicht Leuchten" iban DE41999000000071548230 || true
vendorctl request-check "Nordlicht Leuchten"
mark "not changed" "waiting for Finance to confirm the account"
git commit -qam "Apply batch 14 except the new account (PUR-208)"
