import unittest
import audit


class AuditTest(unittest.TestCase):
    def test_no_public_packet(self):
        with self.assertRaises(ValueError):
            audit.private(audit.ROOT/'tables')

    def test_cross_packet(self):
        audit.reject_shared(['甲乙丙'],[['丁戊己','丁戊己']])
        with self.assertRaises(ValueError):
            audit.reject_shared(['甲乙丙'],[['甲乙，丙']])
        with self.assertRaises(ValueError):
            audit.reject_shared([], [['甲乙丙'],['甲乙丙']])

    def test_audit_path(self):
        self.assertEqual(audit.path5(3,4),'to_mid')
        self.assertEqual(audit.path5(4,4),'stay')
        self.assertEqual(audit.path5(4,6),'from_mid')
        self.assertEqual(audit.path5(7,3),'cross')

    def test_matrix(self):
        a=['yes','no','?','yes']
        b=['yes','yes','no','no']
        q=audit.agreement(a,b)
        self.assertEqual((q['both'],q['yes_yes'],q['yes_no'],q['no_yes']), (3,1,1,1))
        self.assertIsNone(audit.agreement(['?'],['no'])['kappa'])

    def test_background(self):
        b=audit.Block()
        b.add('旧文本')
        r={'u':'a','o':4,'f':[{'t':'当前','x':3}]}
        pool={('a',1):(3,'本人'),('b',3):(3,'旧文本'),('c',4):(3,'未来'),
              ('d',0):(3,'匹配'),('f',1):(2,'异档')}
        self.assertEqual([v['t'] for v in audit.decoys(r,pool,b)],['匹配'])

    def test_offsets(self):
        self.assertEqual(audit.spans('甲乙甲乙','甲乙'),[(0,2),(2,4)])
        self.assertEqual(audit.overlap({'a':dict(start=2,end=4)},[(0,2)]),set())
        self.assertEqual(audit.overlap({'a':dict(start=2,end=4)},[(3,5)]),{'a'})

    def test_split(self):
        card={'topic':'retirement','b':'A','a':'B','f':[{'t':'C'}]}
        x,y=audit.blind(card,'test', [0])
        self.assertEqual(set(x),{'topic','id','before','after'})
        self.assertEqual(set(y),{'id','posts'})
        self.assertEqual(y['posts'],['C'])

    def test_near(self):
        b = audit.Block()
        b.add('ABC 这是一个字符三元组相似性测试过程，主要用于复查旧段。')
        self.assertTrue(b.contains('abc这是一个字符三元组相似性测试过程主要用于复查旧段！'))
        self.assertTrue(b.contains('abc这是一个字符三元组相似性测试过程主要用于复查旧段落'))
        self.assertFalse(b.contains('abc这是一个字符三元组相似性测试过程'))
        self.assertFalse(b.contains('xyz'))

    def test_rule(self):
        self.assertEqual(audit.rule({'a'}, {'a'}, [{'a'}]), 'miss')
        self.assertEqual(audit.rule(set(), set(), [{'a'}]), 'uncoded')
        self.assertEqual(audit.rule(set(), {'a'}, [{'a'}]), 'hit')

    def test_link(self):
        for a,b,s,t,r in [({'x'},set(),{'x'},{'x'},'linked'),
                          ({'x'},{'x'},{'x'},{'x'},'subtracted'),
                          ({'x'},set(),{'x'},set(),'source_span'),
                          ({'x'},set(),set(),set(),'source_code'),
                          (set(),set(),{'x'},{'x'},'after_span')]:
            self.assertEqual(audit.locate(a,b,s,t),r)

    def test_two_pass(self):
        a={'id':'a','new':'no','keep':'yes','replace':'?','weigh':'no','evidence':'x',
           'before':'x','after':'x','changes':'no'}
        audit.validate([a],{'a'},1)
        for rows in [[], [a, a], [dict(a,new='')], [dict(a,before='')]]:
            with self.assertRaises(ValueError):
                audit.validate(rows,{'a'},1)
        with self.assertRaises(ValueError):
            audit.validate([dict(a,uptake='yes',sources='')],{'a'},2)
