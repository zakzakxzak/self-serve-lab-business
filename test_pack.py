"""Recalculate sample, edited and invalid rows. Requires openpyxl and headless LibreOffice."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from openpyxl import load_workbook

book=load_workbook("pricing.xlsx")
s=book['Prices']
assert sum(c.data_type=='f' for row in s for c in row)==200
for r,values in enumerate([[10,0,5,0,0,0,0,50],[20,100,5,0,0,0,1,30],
                            [10,10,12,0,1,0.3,3,25],[15,0,5,0,0,0,10,90],
                            [9.99,0,0,0,0,.30,7.9,0],[15,0,3.456,0,0,0,1,10]],5):
    for j,value in enumerate(values,6):
        s.cell(r,j).value=value
with TemporaryDirectory() as tmp:
    root=Path(tmp)
    book.save(root/'edited.xlsx')
    subprocess.run(['soffice','-env:UserInstallation='+(root/'profile').as_uri(),'--headless','--convert-to','xlsx','--outdir',str(root/'out'),str(root/'edited.xlsx')],check=True,timeout=60)
    result=load_workbook(root/'out/edited.xlsx',data_only=True)['Prices']
    assert abs(result['B3'].value-8.525)<1e-8 and result['E3'].value==20.53
    assert result['E4'].value==26.39
    assert [result.cell(5,k).value for k in range(2,6)]==[5,.5,5,10]
    for r in (6,8,10):
        assert all(result.cell(r,j).value=='Check' for j in range(2,6)),r
    assert result['B7'].value<0 and round(result['B9'].value,2)==8.90
    assert result['B52'].value in ('',None)
print("Workbook checks passed")
