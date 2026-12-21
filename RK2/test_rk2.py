import unittest

from rk2 import GroupKafedra, Kafedra, StudentGroup, query_b1, query_b2, query_b3


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.kafedras = [Kafedra(1, 'ИУ5'), Kafedra(2, 'ИУ6'), Kafedra(3, 'РК6')]
        self.groups = [
            StudentGroup(1, 'Магистров', 15, 1),
            StudentGroup(2, 'Бакалавров', 25, 2),
            StudentGroup(3, 'ИУ5-11Б', 30, 2),
        ]

    def test_b1_sorts_and_joins_primary_department(self):
        self.assertEqual(query_b1(self.groups, self.kafedras), [
            ('Бакалавров', 25, 'ИУ6'),
            ('ИУ5-11Б', 30, 'ИУ6'),
            ('Магистров', 15, 'ИУ5'),
        ])

    def test_b2_counts_and_skips_empty_departments(self):
        self.assertEqual(query_b2(self.groups, self.kafedras), [('ИУ6', 2), ('ИУ5', 1)])

    def test_b3_matches_suffix_and_uses_many_to_many_links(self):
        links = [GroupKafedra(2, 1), GroupKafedra(1, 1),
                 GroupKafedra(2, 2), GroupKafedra(3, 3)]
        self.assertEqual(query_b3(self.groups, self.kafedras, links), {
            'Магистров': ['ИУ5', 'ИУ6'],
            'Бакалавров': ['ИУ6'],
        })


if __name__ == '__main__':
    unittest.main()
