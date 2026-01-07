import feedparser,sqlite3,time

#Collecting feed from US region and storing them in a list
US_Feed=[
"https://www.federalreserve.gov/feeds/press_all.xml",
"https://www.fdic.gov/news/press-releases/index.xml",
"https://www.occ.gov/news-events/newsroom/rss.xml",
"https://www.consumerfinance.gov/about-us/newsroom/press-resources/rss.xml"
]
#Collection feed from India region and storing them in a list
India_feed=[
"https://www.rbi.org.in/Scripts/rss.aspx",
"https://www.sebi.gov.in/sebirss.xml"
]

#defining DB
DB="agent.db"

#Inititalizing DB
def init_db():
    con=sqlite3.connect(DB)
    cur=con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY AUTOINCREMENT,
    region TEXT, source TEXT, title TEXT, link TEXT UNIQUE, published TEXT, summary TEXT,
     status TEXT DEFAULT 'collected', collected_at INTEGER)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS reviews(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                version INTEGER,
                reviewer TEXT,
                decision TEXT, -- 'approve' or 'changes'
                comments TEXT,
                created_at INTEGER)""")
    con.commit();con.close()

#Storing data
def store(region,source,entry):
    con=sqlite3.connect(DB);cur=con.cursor()
    try:
        cur.execute("INSERT INTO items(region,source,title,link,published,summary,collected_at) VALUES(?,?,?,?,?,?,?)",
                    (region,source,entry.get('title',''),entry.get('link',''),entry.get('published',''),entry.get('summary',''),
                     int(time.time())))

        con.commit()
    except sqlite3.IntegrityError:
        pass
    con.close()

#Collecting info
def collect():
    init_db()
    for src in US_Feed:
        d=feedparser.parse(src)
        for e in d.entries: store("US",src,e)
    for src in India_feed:
        d=feedparser.parse(src)
        for e in d.entries: store("India",src,e)

if __name__=="__main__":
    collect()