import unittest
from scripts.validate_iqra_master_register import validate
class MasterRegisterTests(unittest.TestCase):
 def test_master_register_matches_114_surah_catalogue(self):self.assertEqual(validate(),[])
if __name__=="__main__":unittest.main()
