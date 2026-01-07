import sqlite3
from docx import Document
from docx.shared import Pt
DB="agent.db"

#Fetching information for specific region
def fetch(region):
    con=sqlite3.connect(DB); cur=con.cursor()
    cur.execute("SELECT title,link,summary,published,source FROM items WHERE status='verified' AND region=?"
                " ORDER BY published DESC",(region,))
    rows=cur.fetchall(); con.close()
    return rows

#building document
def build_doc():
    doc=Document()
    style=doc.styles['Normal'];style.font.name='Calibri';style.font.size=Pt(11)
    doc.add_heading('Banking Domain weekly Update - US & Inida',level=1)
    doc.add_heading('United States - key Updates',level=2)
    for title,link,summary,pub,source in fetch('US'):
        p=doc.add_paragraph()
        p.add_run(f"*{title} ").bold=True
        p.add_run(f"(Published: {pub})\n")
        p.add_run("Summary: ").bold=True
        p.add_run(summary[:1200]+("..." if len(summary)>1200 else ""))
        p.add_run(f"\nSource: {source} | Full: {link}")
    doc.add_heading('India - Key Updates',level=2)
    for title,link,summary,pub,source in fetch('India'):
        p=doc.add_paragraph()
        p.add_run(f"*{title}").bold=True
        p.add_run(f"(Published: {pub})\n")
        p.add_run("Summary: ").bold=True
        p.add_run(summary[:1200]+("..." if len(summary)>1200 else ""))
        p.add_run(f"\nSource: {source} | Full: {link}")
    doc.save('Banking_Update_Report.docx')
    print("Saved: Banking_Update_Report.docx")

if __name__=="__main__":
    build_doc()