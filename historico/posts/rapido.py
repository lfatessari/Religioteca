"""Roda um script com a leitura de links do openpyxl acelerada (busca por dicionário em vez de lista).
Uso: python3 rapido.py SCRIPT.py args..."""
import sys, runpy
from openpyxl.packaging.relationship import RelationshipList as R
_orig = R.get
def get(self, key):
    d = self.__dict__.get('_idx')
    if d is None or len(d) != len(self):
        d = {}
        for r in self: d.setdefault(r.Id, r)
        self.__dict__['_idx'] = d
    return d[key] if key in d else _orig(self, key)
R.get = get
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
