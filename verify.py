import sqlite3,time
import newspaper
DB="agent.db"

#Function to verify and update
def verify_and_update():
    con=sqlite3.connect(DB);cur=con.cursor()
    cur.execute("SELECT id,link FROM items WHERE status='collected'")
    rows=cur.fetchall()
    for item_id,link in rows:
        try:
            art=newspaper.Article(link)
            art.download();art.parse()
            body=art.text
            cur.execute("UPDATE items SET summary=?,status=?,collected_at=? WHERE id=?",
                        (body[:2000],'verified',int(time.time()),item_id))
            con.commit()
        except Exception:
            cur.execute("UPDATE items SET status='error' WHERE id=?",(item_id,))
            con.commit()
    con.close()

if __name__=="__main__":
    verify_and_update()