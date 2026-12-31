# Instance characteristics

Fresh OsiFeatures extraction; exact raw-row checks define membership.
Native eligibility is a structural check, not a performance label.
Redundant empty rows are counted as other rows; `z26` has 14.
Covering rows and the cohorts after `supplemental` come from the SPPC
extension (`tools/row_scan.cpp`, rows with all −1 coefficients normalised).
Native slack rows are reported only for the original 62 models.

| Instance | Cohort | Rows | Columns | Nonzeros | Partitioning | Packing | Covering | Other rows | Native slack rows | Origin |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| air03 | pure | 124 | 10757 | 91028 | 124 | 0 | 0 | 0 | 118 | MIPLIB 2017 |
| air04 | pure | 823 | 8904 | 72965 | 823 | 0 | 0 | 0 | 0 | MIPLIB 2017 |
| air05 | pure | 426 | 7195 | 52121 | 426 | 0 | 0 | 0 | 0 | MIPLIB 2017 |
| cdc7-4-3-2 | pure | 14478 | 11811 | 259842 | 0 | 14478 | 0 | 0 | 0 | MIPLIB 2017 |
| cod105 | pure | 1024 | 1024 | 57344 | 0 | 1024 | 0 | 0 | 0 | MIPLIB 2017 |
| ds-big | pure | 1042 | 174997 | 4623442 | 1042 | 0 | 0 | 0 | 1042 | MIPLIB 2017 |
| ds | pure | 656 | 67732 | 1024059 | 656 | 0 | 0 | 0 | 656 | MIPLIB 2017 |
| eil33-2 | pure | 32 | 4516 | 44243 | 32 | 0 | 0 | 0 | 32 | MIPLIB 2017 |
| eilA101-2 | pure | 100 | 65832 | 959373 | 100 | 0 | 0 | 0 | 100 | MIPLIB 2017 |
| eilA76 | pure | 75 | 1422 | 10967 | 75 | 0 | 0 | 0 | 75 | Collected application |
| eilB101.2 | pure | 100 | 53444 | 577946 | 100 | 0 | 0 | 0 | 100 | Collected application |
| eilB101 | pure | 100 | 2818 | 24120 | 100 | 0 | 0 | 0 | 100 | Collected application |
| eilB76 | pure | 75 | 1060 | 6296 | 75 | 0 | 0 | 0 | 75 | Collected application |
| eilC76-2 | pure | 75 | 28599 | 314837 | 75 | 0 | 0 | 0 | 75 | MIPLIB 2017 |
| eilC76 | pure | 75 | 1644 | 14673 | 75 | 0 | 0 | 0 | 75 | Collected application |
| eilD76.2 | pure | 75 | 30588 | 381749 | 75 | 0 | 0 | 0 | 75 | Collected application |
| eilD76 | pure | 75 | 1898 | 19111 | 75 | 0 | 0 | 0 | 75 | Collected application |
| irp | pure | 39 | 20315 | 98254 | 39 | 0 | 0 | 0 | 39 | MIPLIB 2017 |
| ivu06-big | pure | 1177 | 2277736 | 23125770 | 1177 | 0 | 0 | 0 | 1177 | MIPLIB 2017 |
| ivu06 | pure | 1177 | 787239 | 8032303 | 1177 | 0 | 0 | 0 | 1177 | MIPLIB 2017 |
| ivu59 | pure | 3436 | 2569996 | 36186332 | 3436 | 0 | 0 | 0 | 3436 | MIPLIB 2017 |
| m100n500k4r1 | pure | 100 | 500 | 2000 | 0 | 100 | 0 | 0 | 0 | Collected application |
| neos-1440225 | pure | 330 | 1285 | 14168 | 330 | 0 | 0 | 0 | 0 | Collected application |
| neos-3226448-wkra | pure | 2208 | 10012 | 40048 | 2208 | 0 | 0 | 0 | 0 | MIPLIB 2017 |
| neos-807456 | pure | 840 | 1635 | 4905 | 840 | 0 | 0 | 0 | 0 | Collected application |
| nw04 | pure | 36 | 87482 | 636666 | 36 | 0 | 0 | 0 | 28 | MIPLIB 2017 |
| p6b | pure | 5852 | 462 | 11704 | 0 | 5852 | 0 | 0 | 0 | Collected application |
| pdistuchoa | pure | 26314 | 500 | 52628 | 0 | 26314 | 0 | 0 | 0 | Collected application |
| sorrell3 | pure | 169162 | 1024 | 338324 | 0 | 169162 | 0 | 0 | 0 | MIPLIB 2017 |
| sorrell4 | pure | 504451 | 2048 | 1008902 | 0 | 504451 | 0 | 0 | 0 | MIPLIB 2017 |
| sorrell7 | pure | 78848 | 2048 | 157696 | 0 | 78848 | 0 | 0 | 0 | MIPLIB 2017 |
| sorrell8 | pure | 18944 | 2046 | 37888 | 0 | 18944 | 0 | 0 | 0 | MIPLIB 2017 |
| t1717 | pure | 551 | 73885 | 325689 | 551 | 0 | 0 | 0 | 326 | MIPLIB 2017 |
| t1722 | pure | 338 | 36630 | 133096 | 338 | 0 | 0 | 0 | 163 | MIPLIB 2017 |
| z26 | pure | 850513 | 17937 | 1715613 | 0 | 850499 | 0 | 14 | 0 | MIPLIB 2017 |
| ponderthis0517-inf | pure | 78 | 975 | 2925 | 26 | 52 | 0 | 0 |  | MIPLIB 2017 |
| rmp01 | supplemental | 2074 | 34544 | 177705 | 565 | 1344 | 0 | 165 | 565 | Collected application |
| rmp02 | supplemental | 2314 | 31195 | 157873 | 745 | 1439 | 0 | 130 | 745 | Collected application |
| rmp03 | supplemental | 2225 | 22821 | 116443 | 766 | 1342 | 0 | 117 | 766 | Collected application |
| rmp04 | supplemental | 2408 | 35127 | 180519 | 861 | 1443 | 0 | 104 | 861 | Collected application |
| rmp05 | supplemental | 292 | 974 | 4523 | 95 | 193 | 0 | 4 | 95 | Collected application |
| rmp06 | supplemental | 254 | 679 | 2923 | 104 | 147 | 0 | 3 | 104 | Collected application |
| rmp07 | supplemental | 322 | 1216 | 5589 | 121 | 200 | 0 | 1 | 121 | Collected application |
| rmp08 | supplemental | 329 | 1044 | 4750 | 122 | 193 | 0 | 14 | 122 | Collected application |
| rmp09 | supplemental | 2534 | 28671 | 151641 | 917 | 1477 | 0 | 140 | 917 | Collected application |
| rmp10 | supplemental | 2471 | 34938 | 188285 | 814 | 1532 | 0 | 125 | 814 | Collected application |
| rmp11 | supplemental | 3295 | 13798 | 80474 | 1443 | 1802 | 0 | 50 | 1443 | Collected application |
| rmp12 | supplemental | 381 | 3045 | 14681 | 116 | 237 | 0 | 28 | 116 | Collected application |
| rmp13 | supplemental | 2888 | 26061 | 159009 | 1213 | 1561 | 0 | 114 | 1213 | Collected application |
| rmp14 | supplemental | 3312 | 20570 | 126155 | 1292 | 1960 | 0 | 60 | 1292 | Collected application |
| rmp15 | supplemental | 4285 | 7500 | 31982 | 2029 | 2224 | 0 | 32 | 2029 | Collected application |
| rmp16 | supplemental | 3959 | 15195 | 96406 | 1941 | 1989 | 0 | 29 | 1941 | Collected application |
| rmp17 | supplemental | 4870 | 10163 | 59859 | 2587 | 2252 | 0 | 31 | 2587 | Collected application |
| rmp18 | supplemental | 3575 | 49498 | 348872 | 1481 | 2003 | 0 | 91 | 1481 | Collected application |
| rmp20 | supplemental | 2730 | 24132 | 117633 | 802 | 1711 | 0 | 217 | 802 | Collected application |
| rmp21 | supplemental | 2744 | 24367 | 122860 | 887 | 1702 | 0 | 155 | 887 | Collected application |
| rmp22 | supplemental | 2604 | 29545 | 143480 | 820 | 1620 | 0 | 164 | 820 | Collected application |
| rmp23 | supplemental | 4061 | 76736 | 340530 | 1736 | 2192 | 0 | 133 | 1736 | Collected application |
| rmp24 | supplemental | 4459 | 76702 | 363813 | 1702 | 2553 | 0 | 204 | 1702 | Collected application |
| rmp25 | supplemental | 4017 | 76755 | 418145 | 1755 | 2083 | 0 | 179 | 1755 | Collected application |
| rmp26 | supplemental | 5376 | 77463 | 341885 | 2463 | 2763 | 0 | 150 | 2463 | Collected application |
| rmp27 | supplemental | 4951 | 77202 | 436558 | 2202 | 2556 | 0 | 193 | 2202 | Collected application |
| rmp28 | supplemental | 4014 | 112261 | 635623 | 1755 | 2077 | 0 | 182 | 1755 | Collected application |
| rmp19 | supplemental | 5024 | 77393 | 372608 | 2393 | 2535 | 0 | 96 |  | Collected application |
| bupa.sc | pure-covering | 5362 | 345 | 42860 | 0 | 0 | 5362 | 0 |  | Collected benchmark |
| ex1010-pi | pure-covering | 1468 | 25200 | 102114 | 0 | 0 | 1468 | 0 |  | MIPLIB 2017 |
| fast0507 | pure-covering | 507 | 63009 | 409349 | 0 | 0 | 507 | 0 |  | MIPLIB 2017 |
| glass-sc | pure-covering | 6119 | 214 | 63918 | 0 | 0 | 6119 | 0 |  | MIPLIB 2017 |
| iis-100-0-cov | pure-covering | 3831 | 100 | 22986 | 0 | 0 | 3831 | 0 |  | Collected benchmark |
| iis-bupa-cov | pure-covering | 4803 | 345 | 38392 | 0 | 0 | 4803 | 0 |  | Collected benchmark |
| iis-glass-cov | pure-covering | 5375 | 214 | 56133 | 0 | 0 | 5375 | 0 |  | MIPLIB 2017 |
| iis-hc-cov | pure-covering | 9727 | 297 | 142971 | 0 | 0 | 9727 | 0 |  | MIPLIB 2017 |
| iis-pima-cov | pure-covering | 7201 | 768 | 71941 | 0 | 0 | 7201 | 0 |  | Collected benchmark |
| monks-2.test.sc | pure-covering | 6543 | 432 | 44897 | 0 | 0 | 6543 | 0 |  | Collected benchmark |
| monks-2.train.sc | pure-covering | 6990 | 169 | 50691 | 0 | 0 | 6990 | 0 |  | Collected benchmark |
| page-blocks.horzline.sc | pure-covering | 7896 | 5473 | 93947 | 0 | 0 | 7896 | 0 |  | Collected benchmark |
| page-blocks.pictures.sc | pure-covering | 5503 | 5473 | 66035 | 0 | 0 | 5503 | 0 |  | Collected benchmark |
| pima.sc | pure-covering | 9044 | 768 | 90346 | 0 | 0 | 9044 | 0 |  | Collected benchmark |
| ramos3 | pure-covering | 2187 | 2187 | 32805 | 0 | 0 | 2187 | 0 |  | MIPLIB 2017 |
| scpj1 | pure-covering | 1000 | 100000 | 1000000 | 0 | 0 | 1000 | 0 |  | OR-Library |
| scpj3 | pure-covering | 1000 | 100000 | 1000000 | 0 | 0 | 1000 | 0 |  | OR-Library |
| scpj4scip | pure-covering | 1000 | 99947 | 999893 | 0 | 0 | 1000 | 0 |  | MIPLIB 2017 |
| scpk1 | pure-covering | 2000 | 100000 | 1000000 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpk1_core | pure-covering | 2000 | 1408 | 15705 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpk2_core | pure-covering | 2000 | 1444 | 15885 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpk3 | pure-covering | 2000 | 100000 | 1000000 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpk3_core | pure-covering | 2000 | 1451 | 15794 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpk4 | pure-covering | 2000 | 100000 | 1000000 | 0 | 0 | 2000 | 0 |  | MIPLIB 2017 |
| scpk4_core | pure-covering | 2000 | 1443 | 15894 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpk5_core | pure-covering | 2000 | 1425 | 15613 | 0 | 0 | 2000 | 0 |  | OR-Library |
| scpl4 | pure-covering | 2000 | 200000 | 2000000 | 0 | 0 | 2000 | 0 |  | MIPLIB 2017 |
| scpm1 | pure-covering | 5000 | 500000 | 6250000 | 0 | 0 | 5000 | 0 |  | MIPLIB 2017 |
| scpn2 | pure-covering | 5000 | 1000000 | 12500000 | 0 | 0 | 5000 | 0 |  | MIPLIB 2017 |
| seymour | pure-covering | 4944 | 1372 | 33549 | 0 | 0 | 4944 | 0 |  | MIPLIB 2017 |
| sts405 | pure-covering | 27270 | 405 | 81810 | 0 | 0 | 27270 | 0 |  | Collected benchmark |
| sts729 | pure-covering | 88452 | 729 | 265356 | 0 | 0 | 88452 | 0 |  | Collected benchmark |
| T1_300_5000_0 | pure-covering | 300 | 300 | 10300 | 0 | 0 | 300 | 0 |  | Collected benchmark |
| T2_200_2000_0 | pure-covering | 200 | 200 | 4200 | 0 | 0 | 200 | 0 |  | Collected benchmark |
| T2_300_1000_0 | pure-covering | 300 | 300 | 2300 | 0 | 0 | 300 | 0 |  | Collected benchmark |
| T2_300_5000_0 | pure-covering | 300 | 300 | 10300 | 0 | 0 | 300 | 0 |  | Collected benchmark |
| v150_d50_2hopCDS | pure-covering | 5587 | 150 | 206279 | 0 | 0 | 5587 | 0 |  | Collected benchmark |
| v150d30-2hopcds | pure-covering | 7822 | 150 | 103991 | 0 | 0 | 7822 | 0 |  | MIPLIB 2017 |
| f2000 | pure-mixed | 10500 | 4000 | 29500 | 0 | 2000 | 8500 | 0 |  | MIPLIB 2017 |
| hanoi5 | pure-mixed | 16399 | 3862 | 39718 | 0 | 1931 | 14468 | 0 |  | MIPLIB 2017 |
| wnq-n100-mw99-14 | pure-mixed | 656900 | 10000 | 1333400 | 0 | 656700 | 200 | 0 |  | MIPLIB 2017 |
| a2864-99blp | spp-dominant | 22117 | 200787 | 20078717 | 17 | 21590 | 0 | 510 |  | MIPLIB 2017 |
| app2-1 | spp-dominant | 1038 | 3283 | 8652 | 0 | 1036 | 0 | 2 |  | MIPLIB 2017 |
| app2-2 | spp-dominant | 335 | 1226 | 3130 | 0 | 333 | 0 | 2 |  | MIPLIB 2017 |
| cap6000 | spp-dominant | 2176 | 6000 | 48243 | 90 | 1905 | 0 | 181 |  | MIPLIB 2017 |
| da_BPWC_3_8_4 | spp-dominant | 662614 | 25450 | 1374129 | 500 | 661615 | 0 | 499 |  | Collected benchmark |
| enigma | spp-dominant | 21 | 100 | 289 | 20 | 0 | 0 | 1 |  | MIPLIB 3 |
| gmut-75-50 | spp-dominant | 2565 | 68865 | 571475 | 0 | 2548 | 0 | 17 |  | MIPLIB 2017 |
| gmut-76-50 | spp-dominant | 2586 | 68865 | 470045 | 0 | 2569 | 0 | 17 |  | MIPLIB 2017 |
| ivu52 | spp-dominant | 2116 | 157591 | 2179476 | 2110 | 0 | 0 | 6 |  | MIPLIB 2017 |
| keller4cpart | spp-dominant | 327198 | 9606 | 663660 | 171 | 317592 | 0 | 9435 |  | Collected benchmark |
| l152lav | spp-dominant | 97 | 1989 | 9922 | 95 | 0 | 0 | 2 |  | MIPLIB 3 |
| mod010 | spp-dominant | 146 | 2655 | 11203 | 144 | 0 | 0 | 2 |  | MIPLIB 2017 |
| n3div36 | spp-dominant | 4484 | 22120 | 340740 | 0 | 4424 | 2 | 58 |  | MIPLIB 2017 |
| neos-1620770 | spp-dominant | 9296 | 792 | 19292 | 35 | 8470 | 0 | 791 |  | Collected benchmark |
| neos-1622252 | spp-dominant | 9695 | 828 | 20125 | 35 | 8855 | 0 | 805 |  | Collected benchmark |
| neos-777800 | spp-dominant | 479 | 6400 | 32000 | 0 | 478 | 0 | 1 |  | Collected benchmark |
| neos-913984 | spp-dominant | 1076 | 76000 | 152000 | 1000 | 0 | 0 | 76 |  | MIPLIB 2017 |
| P1 | spp-dominant | 304432 | 11824 | 620645 | 0 | 292588 | 0 | 11844 |  | Collected benchmark |
| rvb-sub | spp-dominant | 225 | 33765 | 984143 | 223 | 0 | 0 | 2 |  | MIPLIB 2017 |
| trd445c | spp-dominant | 96133 | 1431 | 195080 | 0 | 96132 | 0 | 1 |  | Collected benchmark |
| neos-1516309 | mixed-dominant | 489 | 4500 | 30400 | 0 | 390 | 93 | 6 |  | MIPLIB 2017 |
| neos-1599274 | mixed-dominant | 1237 | 4500 | 46800 | 0 | 1140 | 91 | 6 |  | MIPLIB 2017 |
| seymour-disj-10 | covering-dominant | 5108 | 1209 | 64704 | 0 | 0 | 4808 | 300 |  | Collected benchmark |
| stein15inf | covering-dominant | 37 | 15 | 135 | 0 | 0 | 35 | 2 |  | MIPLIB 2017 |
| stein27 | covering-dominant | 118 | 27 | 378 | 0 | 0 | 117 | 1 |  | MIPLIB 3 |
| stein45 | covering-dominant | 331 | 45 | 1034 | 0 | 0 | 330 | 1 |  | MIPLIB 3 |
| stein45inf | covering-dominant | 332 | 45 | 1079 | 0 | 0 | 330 | 2 |  | MIPLIB 2017 |
| supportcase30 | covering-dominant | 1028 | 1024 | 12288 | 0 | 0 | 1024 | 4 |  | MIPLIB 2017 |
| a05100 | assignment-capacity | 105 | 500 | 1000 | 100 | 0 | 0 | 5 |  | OR-Library |
| a10100 | assignment-capacity | 110 | 1000 | 2000 | 100 | 0 | 0 | 10 |  | OR-Library |
| a10200 | assignment-capacity | 210 | 2000 | 4000 | 200 | 0 | 0 | 10 |  | OR-Library |
| a20200 | assignment-capacity | 220 | 4000 | 8000 | 200 | 0 | 0 | 20 |  | OR-Library |
| c05100 | assignment-capacity | 105 | 500 | 1000 | 100 | 0 | 0 | 5 |  | OR-Library |
| c10100 | assignment-capacity | 110 | 1000 | 2000 | 100 | 0 | 0 | 10 |  | OR-Library |
| c10400 | assignment-capacity | 410 | 4000 | 8000 | 400 | 0 | 0 | 10 |  | OR-Library |
| c201600 | assignment-capacity | 1620 | 32000 | 64000 | 1600 | 0 | 0 | 20 |  | OR-Library |
| c20400 | assignment-capacity | 420 | 8000 | 16000 | 400 | 0 | 0 | 20 |  | OR-Library |
| c60900 | assignment-capacity | 960 | 54000 | 108000 | 900 | 0 | 0 | 60 |  | OR-Library |
| d05100 | assignment-capacity | 105 | 500 | 1000 | 100 | 0 | 0 | 5 |  | OR-Library |
| d10100 | assignment-capacity | 110 | 1000 | 2000 | 100 | 0 | 0 | 10 |  | OR-Library |
| d20200 | assignment-capacity | 220 | 4000 | 8000 | 200 | 0 | 0 | 20 |  | MIPLIB 2017 |
| d801600 | assignment-capacity | 1680 | 128000 | 256000 | 1600 | 0 | 0 | 80 |  | OR-Library |
| e10400 | assignment-capacity | 410 | 4000 | 8000 | 400 | 0 | 0 | 10 |  | OR-Library |
| e201600 | assignment-capacity | 1620 | 32000 | 64000 | 1600 | 0 | 0 | 20 |  | OR-Library |
| e20200 | assignment-capacity | 220 | 4000 | 8000 | 200 | 0 | 0 | 20 |  | OR-Library |
| e401600 | assignment-capacity | 1640 | 64000 | 128000 | 1600 | 0 | 0 | 40 |  | OR-Library |
| e40400 | assignment-capacity | 440 | 16000 | 32000 | 400 | 0 | 0 | 40 |  | OR-Library |
