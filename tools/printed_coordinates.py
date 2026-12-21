"""Document print and catalogue discrepancies without editing source receipts."""
from functools import cache
import json
from history import ROOT,require

@cache
def references():
    return json.loads((ROOT/'israel/inventory/printed-coordinates.json').read_text())

def printed(number, listed, source=None, table=None):
    listing=(references() if table is None else table).get(str(number))
    if listing:
        require(list(listed)==listing['listed'],'Coordinates changed for '+str(number))
        if source:require(source.lower()==listing['source'].lower(),'Wrong documentary override')
        return tuple(listing['printed'])
    return tuple(listed)
