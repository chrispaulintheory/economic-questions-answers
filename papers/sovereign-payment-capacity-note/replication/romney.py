"""Two descriptive tests. Default: replay the extracts. --refresh NEW_DIR: fetch and compare."""
import argparse
import csv
import hashlib
import json
import subprocess
from decimal import Decimal as D
from pathlib import Path
from statistics import mean

HOME = Path(__file__).resolve().parent
TD = 'https://www.treasurydirect.gov/TA_WS/securities/search?startdate=2011-01-01&enddate=2016-12-31&format=json'
FD = ('https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query'
      '?filter=auction_date:gte:2011-01-01,auction_date:lte:2016-12-31&page%5Bsize%5D=5000')
TIC = 'https://ticdata.treasury.gov/Publish/mfhhis01.csv'
FIELDS = """competitiveAuctionCloseDate cusip securityType originalSecurityTerm inflationProtected
cashManagementBill offeringAmount bidToCoverRatio highYield highRate primaryDealersCompetitiveParRecognized
subtotalCompetitiveParRecognizedInsideOfOfferingAmount primaryDealersCompetitiveParAwarded
subtotalCompetitiveParAwardedInsideOfOfferingAmount subtotalNoncompetitiveParAwardedInsideOfOfferingAmount
somaInsideOfOfferingAmount somaNoncompetitiveParAwarded grandTotalParAwarded""".split()


def refresh(folder):
    folder.mkdir(parents=True)
    def get(url, name):
        path = folder / name
        subprocess.run(['curl', '-fsSL', '--retry', '3', '-o', str(path), url], check=True)
        data = path.read_bytes()
        print(hashlib.sha256(data).hexdigest(), url)
        return data

    # TreasuryDirect can return dates outside the requested range. Filter on auction, not issue.
    rows = [r for r in json.loads(get(TD, 'td.json'))
            if '2011' <= r['competitiveAuctionCloseDate'][:4] <= '2016']
    fiscal = json.loads(get(FD, 'fd.json'))['data']
    other = {(r['auction_date'], r['cusip']): r for r in fiscal}
    keys = {(r['competitiveAuctionCloseDate'][:10], r['cusip']) for r in rows}
    assert len(keys) == len(rows) == len(fiscal) and keys == other.keys()
    for r in rows:
        f = other[r['competitiveAuctionCloseDate'][:10], r['cusip']]
        for k, j in [('grandTotalParAwarded', 'total_accepted'),
                     ('primaryDealersCompetitiveParRecognized', 'primary_dealer_tendered'),
                     ('somaNoncompetitiveParAwarded', 'soma_accepted')]:
            assert D(r[k]) == D(f[j])
    with (folder / 'auctions.csv').open('w', newline='') as out:
        w = csv.writer(out, lineterminator='\n')
        w.writerow(FIELDS)
        w.writerows(sorted([r[k] for k in FIELDS] for r in rows))
    get(TIC, 'mfhhis01.csv')
    for name in ['auctions.csv', 'mfhhis01.csv']:
        print(name, 'identical to archive:', (folder / name).read_bytes() == (HOME / name).read_bytes())


def holdings(path):
    rows = list(csv.reader(path.read_text(encoding='latin1').splitlines()))
    countries = ('China, Mainland', 'Russia')
    result = {}
    for i, header in enumerate(rows):
        if header[:1] != ['Country'] or not '2011' <= header[1] <= '2017':
            continue
        year = header[1]
        cols = list(range(1,13))
        if year == '2011':  # Keep June XII, skip older June XI (TIC footnote 16).
            assert rows[i-1][7:9] == ['Jun', 'Jun'] and rows[i-2][7].strip() == 'XII'
            cols = [j for j in range(1,14) if j != 8]
        vals = {r[0]: r for r in rows[i+1:i+50] if r and r[0] in countries}
        months = [rows[i-1][j] for j in cols]
        assert months == 'Dec Nov Oct Sep Aug Jul Jun May Apr Mar Feb Jan'.split()
        for j, col in enumerate(cols):
            result[f'{year}-{12-j:02}'] = tuple(D(vals[c][col]) for c in countries)
    assert len(result) == 84
    return result


def report(folder):
    with (folder / 'auctions.csv').open() as f:
        rows = list(csv.DictReader(f))
    ten, bills = [], []
    for r in rows:
        r['date'] = r['competitiveAuctionCloseDate'][:10]
        offer = D(r['offeringAmount'])
        public = D(r['subtotalCompetitiveParAwardedInsideOfOfferingAmount']) + D(r['subtotalNoncompetitiveParAwardedInsideOfOfferingAmount'])
        assert r['somaInsideOfOfferingAmount'] == 'No'
        assert public + D(r['somaNoncompetitiveParAwarded']) == D(r['grandTotalParAwarded'])
        r['short'] = public < offer
        r['pd'] = D(r['primaryDealersCompetitiveParRecognized']) / offer
        r['share'] = 100 * D(r['primaryDealersCompetitiveParRecognized']) / D(r['subtotalCompetitiveParRecognizedInsideOfOfferingAmount'])
        r['won'] = 100 * D(r['primaryDealersCompetitiveParAwarded']) / public
        r['soma'] = D(r['somaNoncompetitiveParAwarded']) / 10**9
        if r['securityType'] == 'Bill':
            bills.append(r)
        if (r['securityType'], r['originalSecurityTerm'], r['inflationProtected']) == ('Note','10-Year','No'):
            ten.append(r)
    assert len(rows) == len({(r['date'], r['cusip']) for r in rows}) == 1608
    assert len(ten) == len({r['date'][:7] for r in ten}) == 72 and len(bills) == 1068
    print('Cash management bills:', sum(r['cashManagementBill']=='Yes' for r in bills))
    print('Group | N shortfalls PD<=offer minPD/offer minBTC meanPD%competitive meanPD%awards SOMA>0 SOMA($bn) mean/min/max stop (%)')
    for name, group in [('all', rows), ('10y', ten), ('bill', bills)]:
        for label, a, b in [('full','2011','2017'), ('pre','2011','2014-10-30'),
                            ('post','2014-10-30','2017'), ('drawdown','2015-07','2016-12'),
                            ('calendar16','2016','2017')]:
            g = [r for r in group if a <= r['date'] < b]
            rates = [D(r['highRate'] if name=='bill' else r['highYield']) for r in g] if name!='all' else []
            print(name, label, len(g), sum(r['short'] for r in g), sum(r['pd']<=1 for r in g),
                  f"{min(r['pd'] for r in g):.4f}", min(D(r['bidToCoverRatio']) for r in g),
                  *(f'{mean(r[k] for r in g):.2f}' for k in ('share','won')),
                  sum(r['soma']>0 for r in g), f"{sum(r['soma'] for r in g):.3f}",
                  f'{mean(rates):.3f} {min(rates)} {max(rates)}' if rates else 'n/a')
    print('Bills: auction, CUSIP, high discount rate %, cover')
    for r in bills:
        if r['date'] in ('2011-08-08', '2014-10-30', '2014-11-03'):
            print(r['date'], r['cusip'], r['highRate'], r['bidToCoverRatio'])
    print('10y date | high yield % | BTC | PD/offer | PD%competitive | SOMA $bn')
    for r in ten:
        if r['date'][:7] in '2011-07 2011-08 2014-10 2014-11 2015-06 2016-07 2016-11 2016-12'.split():
            print(r['date'], r['highYield'], r['bidToCoverRatio'], f"{r['pd']:.3f} {r['share']:.2f} {r['soma']:.3f}")
    with (HOME / 'yields.csv').open() as f:
        y = {r['date']: D(r['par10']) for r in csv.DictReader(f)}
    print('Daily 10y par (%)', [(d, str(y[d])) for d in ('2013-12-31','2014-10-29','2016-12-30')])
    print('July low', min((v, d) for d, v in y.items() if d.startswith('2016-07')))
    h = holdings(folder / 'mfhhis01.csv')
    print('TIC $bn, mainland China and Russia, levels and changes')
    for d in sorted(h):
        if d.endswith('-12') or d in ('2011-01','2012-03','2012-04','2012-05','2015-06','2016-11'):
            print(d, *h[d])
    for a, b in [('2012-03','2012-04'), ('2012-04','2012-05'), ('2015-12','2016-12'),
                 ('2015-06','2016-11'), ('2013-12','2014-12')]:
        print(a, b, *(v-u for u,v in zip(h[a],h[b])))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', type=Path)
    dest = parser.parse_args().refresh
    if dest:
        refresh(dest)
    report(dest or HOME)
