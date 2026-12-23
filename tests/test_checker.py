import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from checker import check_offer
class T(unittest.TestCase):
 def test_scam(self): self.assertGreaterEqual(check_offer("Pay registration fee, share OTP, no interview, contact gmail.com")["score"],60)
 def test_genuine(self): self.assertLess(check_offer("Interview scheduled at company office, no fee")["score"],30)
if __name__=="__main__": unittest.main()
