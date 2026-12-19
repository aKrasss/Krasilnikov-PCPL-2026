import unittest

from main import (Construct, Lang, ConstructLang,
                  get_one_to_many, get_many_to_many,
                  task_g1, task_g2, task_g3)


class TestRK(unittest.TestCase):

    def setUp(self):
        self.langs = [
            Lang(1, 'Алгол'),
            Lang(2, 'Паскаль'),
            Lang(3, 'Ада'),
            Lang(4, 'Ассемблер'),  
        ]
        self.constructs = [
            Construct(1, 'Цикл for', 85, 1),
            Construct(2, 'Блок begin-end', 60, 1),
            Construct(3, 'Условный оператор if', 95, 2),
            Construct(4, 'Цикл while', 70, 3),
        ]
        self.constructs_langs = [
            ConstructLang(2, 3),
            ConstructLang(1, 1),
            ConstructLang(3, 4),
            ConstructLang(2, 2),
        ]
        self.one_to_many = get_one_to_many(self.langs, self.constructs)
        self.many_to_many = get_many_to_many(self.langs, self.constructs,
                                             self.constructs_langs)

    def test_g1(self):
        expected = {
            'Алгол': ['Цикл for', 'Блок begin-end'],
            'Ада': ['Цикл while'],
        }
        self.assertEqual(task_g1(self.langs, self.one_to_many), expected)

    def test_g2(self):
        expected = [('Паскаль', 95), ('Алгол', 85), ('Ада', 70)]
        self.assertEqual(task_g2(self.langs, self.one_to_many), expected)

    def test_g3(self):
        expected = [
            ('Цикл while', 70, 'Ада'),
            ('Цикл for', 85, 'Алгол'),
            ('Условный оператор if', 95, 'Паскаль'),
            ('Блок begin-end', 60, 'Паскаль'),
        ]
        self.assertEqual(task_g3(self.many_to_many), expected)


if __name__ == '__main__':
    unittest.main()