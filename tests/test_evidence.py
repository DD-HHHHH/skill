
import importlib.util,sqlite3,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("evidence",Path(__file__).resolve().parents[1]/"tools"/"evidence.py")
e=importlib.util.module_from_spec(spec);spec.loader.exec_module(e)
class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.db.row_factory=sqlite3.Row
        self.db.executescript("CREATE TABLE nodes(namespace TEXT,id TEXT,name TEXT,kind TEXT,source TEXT,record TEXT);CREATE TABLE conflicts(namespace TEXT,id TEXT,source TEXT,record TEXT);")
        self.record='{"name":"Synthetic"}'
        self.db.execute("INSERT INTO nodes VALUES(?,?,?,?,?,?)",("fixture","1","Synthetic","COMPONENT","fixture",self.record))
        self.approval={"namespace":"fixture","nodeId":"1","recordSha256":e.digest(self.record),"reviewedBy":"fixture reviewer","reviewEvidence":"fixture only"}
        self.mapping={**self.approval,"webReviewed":True,"webEvidence":"fixture test"}
    def tearDown(self):self.db.close()
    def test_matching_evidence(self):self.assertTrue(e.verify(self.db,[self.approval],[self.mapping])["pass"])
    def test_changed_record(self):
        self.db.execute("UPDATE nodes SET record='{}'")
        self.assertFalse(e.verify(self.db,[self.approval],[self.mapping])["pass"])
    def test_duplicate_source(self):
        self.db.execute("INSERT INTO conflicts VALUES(?,?,?,?)",("fixture","1","fixture","{}"))
        self.assertFalse(e.verify(self.db,[self.approval],[self.mapping])["pass"])
    def test_mapping_requires_evidence(self):
        self.mapping.pop("webEvidence")
        self.assertFalse(e.verify(self.db,[self.approval],[self.mapping])["pass"])
if __name__=="__main__":unittest.main()
