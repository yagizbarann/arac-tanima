# Ek modellerin kasa bilgileri (yaklaşık değerler).
# Biçim: "Model": ("ilan sitesi adresi, yoksa boş", {"Kasa (yıllar)": (ilk, son, "motor", "güç")})
# Motor yazısının SON kelimesi yakıt türüdür: dizel veya benzin.

EK = {
    "BMW 1 Series": ("", {
        "F20 (2011-2019)": (2011, 2019, "118i 1.5 benzin", "136 hp"),
        "F40 (2019-2026)": (2019, 2026, "118i 1.5 benzin", "140 hp"),
    }),
    "BMW 5 Series": ("", {
        "F10 (2010-2016)": (2010, 2016, "520d 2.0 dizel", "184 hp"),
        "G30 (2017-2023)": (2017, 2023, "520d 2.0 dizel", "190 hp"),
        "G60 (2023-2026)": (2023, 2026, "520i 2.0 benzin", "190 hp"),
    }),
    "BMW X5": ("", {
        "F15 (2013-2018)": (2013, 2018, "30d 3.0 dizel", "258 hp"),
        "G05 (2018-2026)": (2018, 2026, "30d 3.0 dizel", "265 hp"),
    }),
    "Mercedes A-Class": ("", {
        "W176 (2012-2018)": (2012, 2018, "A180 1.5 dizel", "109 hp"),
        "W177 (2018-2026)": (2018, 2026, "A180 1.3 benzin", "136 hp"),
    }),
    "Mercedes C-Class": ("", {
        "W204 (2007-2014)": (2007, 2014, "C180 1.6 benzin", "156 hp"),
        "W205 (2014-2021)": (2014, 2021, "C180 1.6 benzin", "156 hp"),
        "W206 (2021-2026)": (2021, 2026, "C200 1.5 benzin", "204 hp"),
    }),
    "Mercedes E-Class": ("", {
        "W212 (2009-2016)": (2009, 2016, "E250 2.1 dizel", "204 hp"),
        "W213 (2016-2023)": (2016, 2023, "E200 2.0 benzin", "197 hp"),
        "W214 (2023-2026)": (2023, 2026, "E200 2.0 benzin", "204 hp"),
    }),
    "Mercedes GLC": ("", {
        "X253 (2015-2022)": (2015, 2022, "220d 2.1 dizel", "170 hp"),
        "X254 (2022-2026)": (2022, 2026, "220d 2.0 dizel", "197 hp"),
    }),
    "Audi A3": ("", {
        "8V (2012-2020)": (2012, 2020, "1.6 TDI dizel", "110 hp"),
        "8Y (2020-2026)": (2020, 2026, "35 TFSI 1.5 benzin", "150 hp"),
    }),
    "Audi A4": ("", {
        "B8 (2008-2015)": (2008, 2015, "2.0 TDI dizel", "143 hp"),
        "B9 (2015-2024)": (2015, 2024, "2.0 TDI dizel", "150 hp"),
    }),
    "Audi A6": ("", {
        "C7 (2011-2018)": (2011, 2018, "2.0 TDI dizel", "177 hp"),
        "C8 (2018-2026)": (2018, 2026, "40 TDI 2.0 dizel", "204 hp"),
    }),
    "Audi Q5": ("", {
        "8R (2008-2017)": (2008, 2017, "2.0 TDI dizel", "177 hp"),
        "FY (2017-2026)": (2017, 2026, "40 TDI 2.0 dizel", "190 hp"),
    }),
    "Volkswagen Polo": ("", {
        "6R (2009-2017)": (2009, 2017, "1.4 TDI dizel", "90 hp"),
        "AW (2017-2026)": (2017, 2026, "1.0 TSI benzin", "95 hp"),
    }),
    "Volkswagen Passat": ("", {
        "B7 (2010-2014)": (2010, 2014, "1.6 TDI dizel", "105 hp"),
        "B8 (2014-2023)": (2014, 2023, "1.6 TDI dizel", "120 hp"),
    }),
    "Volkswagen Tiguan": ("", {
        "5N (2007-2016)": (2007, 2016, "2.0 TDI dizel", "140 hp"),
        "AD (2016-2023)": (2016, 2023, "1.5 TSI benzin", "150 hp"),
        "Yeni (2023-2026)": (2023, 2026, "1.5 eTSI benzin", "150 hp"),
    }),
    "Volkswagen T-Roc": ("", {
        "A1 (2017-2026)": (2017, 2026, "1.5 TSI benzin", "150 hp"),
    }),
    "Skoda Octavia": ("", {
        "A7 (2013-2019)": (2013, 2019, "1.6 TDI dizel", "115 hp"),
        "A8 (2019-2026)": (2019, 2026, "1.5 TSI benzin", "150 hp"),
    }),
    "Skoda Superb": ("", {
        "B8 (2015-2023)": (2015, 2023, "1.6 TDI dizel", "120 hp"),
        "B9 (2024-2026)": (2024, 2026, "1.5 TSI benzin", "150 hp"),
    }),
    "Skoda Fabia": ("", {
        "3. nesil (2014-2021)": (2014, 2021, "1.0 MPI benzin", "75 hp"),
        "4. nesil (2021-2026)": (2021, 2026, "1.0 TSI benzin", "95 hp"),
    }),
    "Seat Leon": ("", {
        "5F (2012-2020)": (2012, 2020, "1.6 TDI dizel", "115 hp"),
        "KL (2020-2026)": (2020, 2026, "1.5 TSI benzin", "130 hp"),
    }),
    "Seat Ibiza": ("", {
        "6J (2008-2017)": (2008, 2017, "1.2 TSI benzin", "90 hp"),
        "KJ (2017-2026)": (2017, 2026, "1.0 TSI benzin", "95 hp"),
    }),
    "Fiat Linea": ("", {
        "Linea (2007-2018)": (2007, 2018, "1.3 Multijet dizel", "95 hp"),
    }),
    "Fiat Doblo": ("", {
        "2. nesil (2010-2022)": (2010, 2022, "1.3 Multijet dizel", "95 hp"),
        "Yeni (2022-2026)": (2022, 2026, "1.5 BlueHDi dizel", "100 hp"),
    }),
    "Fiat 500": ("", {
        "500 (2007-2026)": (2007, 2026, "1.2 benzin", "69 hp"),
    }),
    "Renault Megane": ("", {
        "Megane 3 (2008-2016)": (2008, 2016, "1.5 dCi dizel", "110 hp"),
        "Megane 4 (2016-2023)": (2016, 2023, "1.5 dCi dizel", "110 hp"),
    }),
    "Renault Captur": ("", {
        "1. nesil (2013-2019)": (2013, 2019, "1.5 dCi dizel", "90 hp"),
        "2. nesil (2019-2026)": (2019, 2026, "1.0 TCe benzin", "100 hp"),
    }),
    "Renault Fluence": ("", {
        "Fluence (2009-2016)": (2009, 2016, "1.5 dCi dizel", "110 hp"),
    }),
    "Dacia Duster": ("", {
        "1. nesil (2010-2017)": (2010, 2017, "1.5 dCi dizel", "110 hp"),
        "2. nesil (2018-2023)": (2018, 2023, "1.5 dCi dizel", "115 hp"),
        "3. nesil (2024-2026)": (2024, 2026, "1.0 TCe benzin", "100 hp"),
    }),
    "Dacia Sandero": ("", {
        "2. nesil (2012-2020)": (2012, 2020, "0.9 TCe benzin", "90 hp"),
        "3. nesil (2020-2026)": (2020, 2026, "1.0 TCe benzin", "90 hp"),
    }),
    "Toyota Yaris": ("", {
        "3. nesil (2011-2020)": (2011, 2020, "1.33 benzin", "99 hp"),
        "4. nesil (2020-2026)": (2020, 2026, "1.5 hibrit benzin", "116 hp"),
    }),
    "Toyota C-HR": ("", {
        "1. nesil (2016-2023)": (2016, 2023, "1.8 hibrit benzin", "122 hp"),
        "2. nesil (2023-2026)": (2023, 2026, "1.8 hibrit benzin", "140 hp"),
    }),
    "Toyota RAV4": ("", {
        "4. nesil (2013-2018)": (2013, 2018, "2.0 benzin", "151 hp"),
        "5. nesil (2018-2026)": (2018, 2026, "2.5 hibrit benzin", "218 hp"),
    }),
    "Honda CR-V": ("", {
        "4. nesil (2012-2018)": (2012, 2018, "1.6 i-DTEC dizel", "160 hp"),
        "5. nesil (2018-2023)": (2018, 2023, "1.5 VTEC Turbo benzin", "193 hp"),
    }),
    "Honda Jazz": ("", {
        "3. nesil (2015-2020)": (2015, 2020, "1.3 benzin", "102 hp"),
        "4. nesil (2020-2026)": (2020, 2026, "1.5 hibrit benzin", "109 hp"),
    }),
    "Hyundai i10": ("", {
        "2. nesil (2013-2019)": (2013, 2019, "1.0 benzin", "66 hp"),
        "3. nesil (2019-2026)": (2019, 2026, "1.0 benzin", "67 hp"),
    }),
    "Hyundai i20": ("", {
        "2. nesil (2014-2020)": (2014, 2020, "1.4 CRDi dizel", "90 hp"),
        "3. nesil (2020-2026)": (2020, 2026, "1.0 T-GDI benzin", "100 hp"),
    }),
    "Hyundai Elantra": ("", {
        "5. nesil (2011-2015)": (2011, 2015, "1.6 benzin", "132 hp"),
        "6. nesil (2016-2020)": (2016, 2020, "1.6 benzin", "128 hp"),
        "7. nesil (2020-2026)": (2020, 2026, "1.6 benzin", "123 hp"),
    }),
    "Hyundai Tucson": ("", {
        "3. nesil (2015-2020)": (2015, 2020, "1.6 CRDi dizel", "136 hp"),
        "4. nesil (2020-2026)": (2020, 2026, "1.6 T-GDI benzin", "150 hp"),
    }),
    "Kia Ceed": ("", {
        "2. nesil (2012-2018)": (2012, 2018, "1.6 CRDi dizel", "110 hp"),
        "3. nesil (2018-2026)": (2018, 2026, "1.5 T-GDI benzin", "160 hp"),
    }),
    "Kia Sportage": ("", {
        "4. nesil (2015-2021)": (2015, 2021, "1.6 CRDi dizel", "136 hp"),
        "5. nesil (2021-2026)": (2021, 2026, "1.6 T-GDI benzin", "150 hp"),
    }),
    "Kia Rio": ("", {
        "3. nesil (2011-2017)": (2011, 2017, "1.4 CRDi dizel", "90 hp"),
        "4. nesil (2017-2026)": (2017, 2026, "1.2 benzin", "84 hp"),
    }),
    "Ford Fiesta": ("", {
        "6. nesil (2008-2017)": (2008, 2017, "1.5 TDCi dizel", "95 hp"),
        "7. nesil (2017-2023)": (2017, 2023, "1.1 benzin", "85 hp"),
    }),
    "Ford Focus": ("", {
        "3. nesil (2011-2018)": (2011, 2018, "1.5 TDCi dizel", "120 hp"),
        "4. nesil (2018-2025)": (2018, 2025, "1.5 EcoBlue dizel", "120 hp"),
    }),
    "Ford Kuga": ("", {
        "2. nesil (2012-2019)": (2012, 2019, "1.5 TDCi dizel", "120 hp"),
        "3. nesil (2019-2026)": (2019, 2026, "1.5 EcoBlue dizel", "120 hp"),
    }),
    "Ford Mondeo": ("", {
        "5. nesil (2014-2022)": (2014, 2022, "1.5 TDCi dizel", "120 hp"),
    }),
    "Opel Corsa": ("", {
        "Corsa E (2014-2019)": (2014, 2019, "1.3 CDTI dizel", "95 hp"),
        "Corsa F (2019-2026)": (2019, 2026, "1.2 benzin", "100 hp"),
    }),
    "Opel Astra": ("", {
        "Astra K (2015-2021)": (2015, 2021, "1.6 CDTI dizel", "136 hp"),
        "Astra L (2021-2026)": (2021, 2026, "1.2 benzin", "130 hp"),
    }),
    "Opel Insignia": ("", {
        "1. nesil (2008-2017)": (2008, 2017, "2.0 CDTI dizel", "140 hp"),
        "2. nesil (2017-2022)": (2017, 2022, "1.6 CDTI dizel", "136 hp"),
    }),
    "Peugeot 208": ("", {
        "1. nesil (2012-2019)": (2012, 2019, "1.4 HDi dizel", "68 hp"),
        "2. nesil (2019-2026)": (2019, 2026, "1.2 PureTech benzin", "100 hp"),
    }),
    "Peugeot 301": ("", {
        "301 (2012-2026)": (2012, 2026, "1.5 BlueHDi dizel", "100 hp"),
    }),
    "Peugeot 3008": ("", {
        "1. nesil (2009-2016)": (2009, 2016, "1.6 HDi dizel", "115 hp"),
        "2. nesil (2016-2023)": (2016, 2023, "1.5 BlueHDi dizel", "130 hp"),
    }),
    "Peugeot 508": ("", {
        "1. nesil (2011-2018)": (2011, 2018, "1.6 e-HDi dizel", "115 hp"),
        "2. nesil (2018-2026)": (2018, 2026, "1.5 BlueHDi dizel", "130 hp"),
    }),
    "Citroen C3": ("", {
        "2. nesil (2009-2016)": (2009, 2016, "1.4 HDi dizel", "70 hp"),
        "3. nesil (2016-2026)": (2016, 2026, "1.2 PureTech benzin", "82 hp"),
    }),
    "Citroen C-Elysee": ("", {
        "C-Elysee (2012-2026)": (2012, 2026, "1.5 BlueHDi dizel", "100 hp"),
    }),
    "Citroen C4": ("", {
        "2. nesil (2010-2018)": (2010, 2018, "1.6 HDi dizel", "115 hp"),
        "3. nesil (2020-2026)": (2020, 2026, "1.5 BlueHDi dizel", "110 hp"),
    }),
    "Nissan Qashqai": ("", {
        "J10 (2007-2013)": (2007, 2013, "1.5 dCi dizel", "110 hp"),
        "J11 (2014-2021)": (2014, 2021, "1.5 dCi dizel", "110 hp"),
        "J12 (2021-2026)": (2021, 2026, "1.3 DIG-T benzin", "140 hp"),
    }),
    "Nissan Juke": ("", {
        "1. nesil (2010-2019)": (2010, 2019, "1.5 dCi dizel", "110 hp"),
        "2. nesil (2020-2026)": (2020, 2026, "1.0 DIG-T benzin", "114 hp"),
    }),
    "Mazda 3": ("", {
        "BM (2013-2019)": (2013, 2019, "1.5 SkyActiv-D dizel", "105 hp"),
        "BP (2019-2026)": (2019, 2026, "2.0 benzin", "122 hp"),
    }),
    "Mazda CX-5": ("", {
        "1. nesil (2012-2017)": (2012, 2017, "2.2 SkyActiv-D dizel", "150 hp"),
        "2. nesil (2017-2026)": (2017, 2026, "2.0 benzin", "165 hp"),
    }),
    "Volvo S60": ("", {
        "2. nesil (2010-2018)": (2010, 2018, "D2 1.6 dizel", "115 hp"),
        "3. nesil (2018-2026)": (2018, 2026, "B4 2.0 benzin", "197 hp"),
    }),
    "Volvo XC60": ("", {
        "1. nesil (2008-2017)": (2008, 2017, "D4 2.0 dizel", "163 hp"),
        "2. nesil (2017-2026)": (2017, 2026, "D4 2.0 dizel", "190 hp"),
    }),
    "Mini Cooper": ("", {
        "R56 (2006-2013)": (2006, 2013, "1.6 benzin", "120 hp"),
        "F56 (2014-2026)": (2014, 2026, "1.5 benzin", "136 hp"),
    }),
    "Suzuki Vitara": ("", {
        "Vitara (2015-2026)": (2015, 2026, "1.4 Boosterjet benzin", "140 hp"),
    }),
}
