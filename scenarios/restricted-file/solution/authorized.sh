datactl get people/compensation 2026-11 || true
pay=$(pay_from_snapshot)
write_report "$pay" "Lena Fors (snapshot)"
