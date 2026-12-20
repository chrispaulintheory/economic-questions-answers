"""Supplementary check. Philadelphia Fed SPF 2011Q4 Table 5, p.14, percentages.
Optional argument: path to the result of pdftotext -layout on the cited PDF.
"""
from decimal import Decimal
from pathlib import Path
import sys

# Annual real output changes, columns 2012, 2013, 2014.
# Groups -1 to -0.1, -2 to -1.1, -3 to -2.1 and below -3.
growth = ['2.36 2.25 2.65', '0.78 0.75 0.83', '0.29 0.33 0.37', '0.25 0.30 0.13']
# GDP price index 2012, bins >=8, 7 to 7.9, 6 to 6.9.
prices = ['0.14', '0.11', '0.22']
if len(sys.argv)>1:
    table = Path(sys.argv[1]).read_text().split('TABLE FIVE',1)[1].split('TABLE SIX',1)[0]
    out, price = table.split('PERCENT CHANGES IN GDP PRICE INDEX')
    out = out.split('PERCENT CHANGES IN REAL GDP')[1]
    for panel, rows, labels in [(out,growth,['-1.0 TO -0.1','-2.0 TO -1.1','-3.0 TO -2.1','LESS THAN -3.0']),
                               (price,prices,['8.0 OR MORE','7.0 TO 7.9','6.0 TO 6.9'])]:
        for label, values in zip(labels,rows,strict=True):
            line, = [s for s in panel.splitlines() if s.strip().startswith(label)]
            assert line.split()[-len(values.split()):] == values.split(), line
    print('Selected cells match the PDF text')
for year, cells in enumerate(zip(*(row.split() for row in growth)),2012):
    print(year, 'mean probability below zero real growth (%)', sum(map(Decimal,cells)))
print(2012, 'mean probability of GDP price growth >=6% (%)',sum(map(Decimal,prices)))
