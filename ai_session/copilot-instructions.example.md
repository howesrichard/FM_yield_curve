# Conventions for this repository

- Rates, yields and coupon rates are decimals per year: 0.05 is 5%. Time is in years.
- Zero rates are continuously compounded. A bond yield is compounded at the bond's coupon frequency. A bank bill yield is simple interest on actual/365.
- Do not add a new library. Use what is already in `requirements.txt`.
- Tests are run with `python3 -m pytest` from the repository folder. Do not change a test to make it pass.
- Never change the files under `data/`.
- Write comments, docstrings and text in Australian spelling.
