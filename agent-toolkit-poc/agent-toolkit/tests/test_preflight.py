import pathlib, tempfile, shutil, unittest, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from preflight import check
class Preflight(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root=pathlib.Path(self.temp.name); shutil.copytree(ROOT/'.agents',self.root/'.agents')
    def test_clean(self): check(self.root)
    def test_conflict(self):
        (self.root/'AGENTS.md').write_text('existing')
        with self.assertRaises(ValueError): check(self.root)
    def test_owned_link(self):
        (self.root/'AGENTS.md').symlink_to('.agents/AGENTS.md'); check(self.root)
    def test_parent(self):
        (self.root/'.github').symlink_to(self.root/'.agents')
        with self.assertRaises(ValueError): check(self.root)
    def test_duplicate(self):
        (self.root/'.github').mkdir(); (self.root/'.github/copilot-instructions.md').write_text('existing')
        with self.assertRaises(ValueError): check(self.root)
    def test_source_link(self):
        p=self.root/'.agents/roles/opencode/build.md'; p.unlink(); p.symlink_to('/etc/passwd')
        with self.assertRaises(ValueError): check(self.root)
    def test_escape(self):
        p=self.root/'.agents/agentsync.toml'; p.write_text(p.read_text().replace('destination = "AGENTS.md"','destination = "../AGENTS.md"'))
        with self.assertRaises(ValueError): check(self.root)
    def test_config_symlink(self):
        p=self.root/'.agents/agentsync.toml'; q=self.root/'external.toml';p.rename(q);p.symlink_to(q)
        with self.assertRaises(ValueError): check(self.root)
