import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ReleaseContract(unittest.TestCase):
 def test_required_files(self):
  for p in ['LICENSE','CLAUDE.md','README.md','START-HERE.md','interactive-setup.html','04-WORKFLOW/Interactive-UX-Contract.md']:
   self.assertTrue((ROOT/p).is_file(),p)
 def test_permission_first(self):
  s=(ROOT/'CLAUDE.md').read_text()
  self.assertLess(s.index('Before ANY design interview'),s.index('# FRC AI CAD'))
  self.assertIn('Continue to [next phase]',s)
 def test_ui_local_only(self):
  s=(ROOT/'interactive-setup.html').read_text()
  self.assertIn('does NOT grant computer access',s)
  self.assertIn('Copy prompt',s)
if __name__=='__main__':unittest.main()
