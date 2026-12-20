import zipfile,xml.etree.ElementTree as ET
def read(file):
    z=zipfile.ZipFile(file)
    strings=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}row'):
        vals={}
        for c in r.findall('{*}c'):
            v=c.findtext('{*}v')
            if v:vals[c.get('r').rstrip('0123456789')]=strings[int(v)] if c.get('t')=='s' else v
        yield vals
