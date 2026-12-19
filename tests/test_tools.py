import sys,unittest,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'tools'))
import mechanism_calcs as m
class TestReferenceCalculations(unittest.TestCase):
 def test_chain_equal(self):
  x=m.chain(20,20,6.35,127)
  self.assertAlmostEqual(x['approx_links'],60)
 def test_belt_equal(self):
  x=m.belt(50,50,100)
  self.assertAlmostEqual(x['approx_pitch_length_mm'],200+math.pi*50,places=2)
 def test_elevator(self):
  x=m.elevator(5,0,20,1,1)
  self.assertAlmostEqual(x['estimated_drum_torque_Nm'],0.981,places=3)
 def test_bad_geometry(self):
  with self.assertRaises(ValueError): m.belt(10,100,20)
import math
if __name__=='__main__':unittest.main()
