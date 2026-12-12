import json, sqlite3, sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import knowledge as kb

class Directory(unittest.TestCase):
    def test_categories_and_identity(self):
        meta=kb.read("knowledge/catalog.json")
        for ns,start,count in [("drafts","0:1",14),("components","750:23479",78)]:
            pages={p["page"]:p for p in meta[ns]}
            self.assertIn(start,pages)
            self.assertEqual(len(pages),count+1)
            self.assertTrue(all(p["category"] and (kb.ROOT/p["file"]).exists() for p in pages.values()))
            self.assertEqual(set(pages)-{"root"},{k.replace("-",":") for k in kb.read(kb.SOURCES[ns]+"/pages.json")})
        self.assertEqual(kb.read("knowledge/coverage.json")["newIDs"],154)

    def test_persisted_updates(self):
        with kb.contextlib.closing(sqlite3.connect(":memory:")) as c:
            c.executescript("""
                CREATE TABLE resource(ns,id,title,kind,parent,page,master,source,sha,hidden,variant,hasInteraction,PRIMARY KEY(ns,id));
                CREATE TABLE canvas(ns,page,original,category,target);
                INSERT INTO canvas VALUES('drafts','108730:195846','数据挖掘','数据挖掘',NULL);
                INSERT INTO canvas VALUES('drafts','108870:124080','卡包','卡包',NULL);
                INSERT INTO resource VALUES('drafts','108840:372060','数据挖掘','FRAME','108730:195846','108730:195846',NULL,'test','test',0,0,0);
                INSERT INTO resource VALUES('drafts','child','child','TEXT','108840:372060','108730:195846',NULL,'test','test',0,0,0);
            """)
            c.row_factory=sqlite3.Row
            kb.overlay(c)
            self.assertFalse(kb.search(c,title="child"))
            self.assertEqual(len(kb.search(c,title="child",history=True)),1)
            self.assertEqual(len(kb.detail(c,"drafts","108922:390940",True)["nodes"]),143)

    @unittest.skipUnless(kb.DEFAULT.exists(),"requires knowledge.py build")
    def test_real_queries_after_reopen(self):
        with kb.contextlib.closing(sqlite3.connect(kb.DEFAULT)) as c:
            c.row_factory=sqlite3.Row
            self.assertEqual(len(kb.search(c,ns="drafts",title="数据挖掘",kind="FRAME",parent="108730:195846")),6)
            self.assertEqual(len(kb.detail(c,"drafts","108922:390940",True)["nodes"]),143)
            self.assertEqual(kb.search(c,title="番外设计-卡包",kind="CANVAS")[0]["id"],"108870:124080")
            self.assertTrue(kb.search(c,keyword="筛选器",category="06-form-input",kind="CANVAS"))
            button=kb.detail(c,"components","22709:33461",True)
            self.assertEqual(button["variantParent"],"22709:32356")
            self.assertIn("16:58",button["relatedStyles"])
            self.assertIn("22709:33389",button["transitions"])
            self.assertTrue(kb.search(c,ns="drafts",used_by="102745:96189"))
            self.assertEqual(len(kb.search(c,node="0:1")),2)
