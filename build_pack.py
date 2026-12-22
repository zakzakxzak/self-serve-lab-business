"""Build pricing.xlsx with Python and XlsxWriter. Run in a disposable output directory."""
from datetime import datetime
from math import ceil
from fractions import Fraction as F
import xlsxwriter

book=xlsxwriter.Workbook("pricing.xlsx")
book.set_properties({"created":datetime(2026,12,22),"title":"Seller desk · CAD"})
guide=book.add_worksheet("Start")
sheet=book.add_worksheet("Prices")
def fmt(bg,fg="#173936",**options):
    return book.add_format(dict(bg_color=bg,font_color=fg,font_name="Calibri",font_size=12,valign="vcenter",**options))
title=fmt("#10443F","#FFFFFF",bold=True)
label=fmt("#D7EDDF",bold=True)
note=fmt("#F3F6EE",text_wrap=True)
for tab in (sheet,guide):
    tab.hide_gridlines(2)
    tab.set_default_row(29)
guide.set_column(0,0,39)
guide.write("A1","SELLER DESK    /    CAD     •     01",title)
for i,(h,b) in enumerate([
 ("01    Make a copy","Open Prices. Each row models one item. Replace the two sample rows or duplicate a row for a different promotion."),
 ("02    Edit yellow cells only","Enter all eight numbers, including zeros. Enter 10 for 10%. Use at most two decimal places. Split per-order charges across items."),
 ("03    Read the results","B shows contribution after discount, costs and fees. C is the margin on discounted sales. D and E are list prices before the discount."),
 ("04    Check the sample","The first row should show $8.53 contribution and a $20.53 target. If it does not, check formula compatibility before relying on the file."),
 ("05    Assumptions","Fees apply to discounted sales. Estimates exclude tax, overhead, refunds and buyer-paid shipping. Processor rounding may differ."),
 ("06    Save privately","Keep the original blank copy. Avoid customer names. Use the same currency throughout. This file has no macros or external links.")
]):
    guide.write(1+2*i,0,h,label)
    guide.set_row(2+2*i,94)
    guide.write(2+2*i,0,b,note)
sheet.freeze_panes(2,1)
sheet.set_column("A:A",16)
sheet.set_column("B:M",15)
sheet.merge_range("A1:E1","RESULTS   /   CAD     •     compare before listing",title)
sheet.merge_range("F1:M1","INPUTS     •     enter percentages as 10 for 10%     •     enter zero where needed",title)
sheet.write_row("A2",["Item","Contribution","Margin","Break-even","Target list","List price","Discount %","Cost + labour","Packaging","Shipping","Fixed fee","Fee %","Target %"],label)
cash='"$"#,##0.00;[Red]("$"#,##0.00);"$"0.00'
outputs=[fmt("#E9F4EF",num_format=n) for n in (cash,'0.00%',cash,cash)]
inputs=[fmt("#FFF0C8",num_format='0.00' if i in [1,6,7] else cash) for i in range(8)]
examples=[("Mug",25,10,10,1,2,.3,3,25),("Mug sale",25,30,10,1,2,.3,3,25)]
for r in range(3,53):
    data=examples[r-3] if r<5 else ("",)+("",)*8
    sheet.write(r-1,0,data[0],fmt("#FFF0C8"))
    for j,v in enumerate(data[1:]):
        sheet.write(r-1,5+j,v,inputs[j])
    revenue=f'F{r}*(1-G{r}/100)'
    cost=f'SUM(H{r}:K{r})'
    valid=f'AND(COUNT(F{r}:M{r})=8,MIN(F{r}:M{r})>=0,F{r}>0,G{r}<100,L{r}+M{r}<100,MAX(F{r}:M{r})<10000000,SUMPRODUCT(--(ROUND(F{r}:M{r},2)=F{r}:M{r}))=8)'
    expressions=[f'{revenue}*(1-L{r}/100)-{cost}',f'B{r}/({revenue})']
    for rate in ('0',f'M{r}'):
        expressions.append(f'ROUNDUP(ROUND({cost}/((1-G{r}/100)*(1-(L{r}+{rate})/100)),9),2)')
    cache=['']*4
    if r<5:
        rev=25*(1-F(data[2],100))
        profit=rev*F(97,100)-F(133,10)
        cache=[float(profit),float(profit/rev)]+[ceil(F(133,10)*100/((1-F(data[2],100))*F(p,100)))/100 for p in (97,72)]
    for i,expr in enumerate(expressions):
        formula=f'=IF(COUNTA(F{r}:M{r})=0,"",IFERROR(IF({valid},{expr},"Check"),"Check"))'
        sheet.write_formula(r-1,i+1,formula,outputs[i],cache[i])
sheet.data_validation('F3:M52',{'validate':'decimal','criteria':'between','minimum':0,'maximum':9999999.99})
sheet.conditional_format('B3:B52',{'type':'cell','criteria':'<','value':0,'format':fmt('#FFD9D2')})
book.close()
