from operator import itemgetter


class Construct:
    def __init__(self, id, name, freq, lang_id):
        self.id = id
        self.name = name
        self.freq = freq
        self.lang_id = lang_id


class Lang:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class ConstructLang:
    def __init__(self, lang_id, construct_id):
        self.lang_id = lang_id
        self.construct_id = construct_id


langs = [
    Lang(1, 'Алгол'),
    Lang(2, 'Паскаль'),
    Lang(3, 'Ада'),
    Lang(4, 'Си'),
    Lang(11, 'Алгол-68'),
    Lang(22, 'Модула-2'),
    Lang(33, 'Ассемблер'),
]

constructs = [
    Construct(1, 'Цикл for', 85, 1),
    Construct(2, 'Условный оператор if', 95, 2),
    Construct(3, 'Цикл while', 70, 3),
    Construct(4, 'Оператор case', 40, 3),
    Construct(5, 'Оператор goto', 10, 4),
    Construct(6, 'Блок begin-end', 60, 1),
]

constructs_langs = [
    ConstructLang(1, 1),
    ConstructLang(1, 6),
    ConstructLang(2, 2),
    ConstructLang(2, 6),
    ConstructLang(3, 3),
    ConstructLang(3, 4),
    ConstructLang(4, 5),
    ConstructLang(4, 2),
    ConstructLang(11, 1),
    ConstructLang(11, 5),
    ConstructLang(22, 4),
    ConstructLang(22, 3),
    ConstructLang(33, 5),
]


def get_one_to_many(langs, constructs):
    return [(c.name, c.freq, l.name)
            for l in langs
            for c in constructs
            if c.lang_id == l.id]


def get_many_to_many(langs, constructs, constructs_langs):
    many_to_many_temp = [(l.name, cl.lang_id, cl.construct_id)
                         for l in langs
                         for cl in constructs_langs
                         if l.id == cl.lang_id]
    return [(c.name, c.freq, lang_name)
            for lang_name, lang_id, construct_id in many_to_many_temp
            for c in constructs if c.id == construct_id]


def task_g1(langs, one_to_many, letter='А'):
    return {l.name: [c for c, _, ln in one_to_many if ln == l.name]
            for l in langs
            if l.name.startswith(letter)
            and any(ln == l.name for _, _, ln in one_to_many)}


def task_g2(langs, one_to_many):
    res_unsorted = []
    for l in langs:
        l_freqs = [f for _, f, ln in one_to_many if ln == l.name]
        if l_freqs:
            res_unsorted.append((l.name, max(l_freqs)))
    return sorted(res_unsorted, key=itemgetter(1), reverse=True)


def task_g3(many_to_many):
    return sorted(many_to_many, key=itemgetter(2))


def main():
    one_to_many = get_one_to_many(langs, constructs)
    many_to_many = get_many_to_many(langs, constructs, constructs_langs)

    print('Задание Г1')
    print(task_g1(langs, one_to_many))

    print('\nЗадание Г2')
    print(task_g2(langs, one_to_many))

    print('\nЗадание Г3')
    print(task_g3(many_to_many))


if __name__ == '__main__':
    main()