from nebli.projecao import project
import unittest

class ProjectionTests(unittest.TestCase):
    def setup_data(self):
        cards=[(i,2,2,100,0,0,1) for i in range(10)] + [(i+10,0,0,0,0,0,0) for i in range(4)]
        logs=[(i,1,3,1,1,0) for i in range(5)] + [(i,2,3,1,1,1) for i in range(30)]
        return cards,logs

    def test_backlog_recurrence_and_finite_stock(self):
        cards,logs=self.setup_data()
        out=project(cards,logs,today=101,now=0,new_per_day=2,horizon=4)
        self.assertEqual(out['daily'],[10,12,14,14])
        self.assertEqual(out['learned'],[12,14,14,14])
        self.assertEqual(out['cumulative'],[10,22,36,50])

    def test_suspended_excluded_and_zero_new(self):
        cards,logs=self.setup_data(); cards[0]=(0,2,-1,100,0,0,1)
        out=project(cards,logs,today=101,now=0,new_per_day=0,horizon=2)
        self.assertEqual(out['daily'],[9,9])
        self.assertEqual(out['learned'],[9,9])

    def test_empty_does_not_invent_prediction(self):
        self.assertFalse(project([],[],today=0,now=0,new_per_day=20)['available'])

