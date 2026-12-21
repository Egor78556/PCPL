from operator import itemgetter

class StudentGroup:
    """Студенческая группа"""
    def __init__(self, id, name, students_count, kafedra_id):
        self.id = id
        self.name = name
        self.students_count = students_count
        self.kafedra_id = kafedra_id

class Kafedra:
    """Кафедра"""
    def __init__(self, id, name):
        self.id = id
        self.name = name

class GroupKafedra:
    """Студенческие группы кафедры для реализации связи многие-ко-многим"""
    def __init__(self, kafedra_id, group_id):
        self.kafedra_id = kafedra_id
        self.group_id = group_id

def query_b1(groups, kafedras):
    """Соединяет группы с основными кафедрами и сортирует по группе."""
    rows = [(g.name, g.students_count, k.name)
            for k in kafedras for g in groups if g.kafedra_id == k.id]
    return sorted(rows, key=itemgetter(0))


def query_b2(groups, kafedras):
    """Подсчитывает группы каждой непустой кафедры."""
    counts = {}
    for group in groups:
        counts[group.kafedra_id] = counts.get(group.kafedra_id, 0) + 1
    rows = [(k.name, counts[k.id]) for k in kafedras if k.id in counts]
    return sorted(rows, key=itemgetter(1), reverse=True)


def query_b3(groups, kafedras, links):
    """Выбирает группы на «ов» и перечисляет связанные кафедры."""
    departments = {}
    for kafedra in kafedras:
        for link in links:
            if link.kafedra_id == kafedra.id:
                departments.setdefault(link.group_id, []).append(kafedra.name)
    return {g.name: departments.get(g.id, []) for g in groups if g.name.endswith('ов')}


def demo_data():
    # Кафедры
    kafedras = [
        Kafedra(1, 'ИУ5 (Системы обработки информации и управления)'),
        Kafedra(2, 'ИУ6 (Компьютерные системы и сети)'),
        Kafedra(3, 'РК6 (САПР)')
    ]
    
    # Студенческие группы 
    groups = [
        StudentGroup(1, 'Бакалавров', 25, 1),
        StudentGroup(2, 'Магистров', 15, 1),
        StudentGroup(3, 'Специалистов', 20, 2),
        StudentGroup(4, 'Аспирантов', 5, 2),
        StudentGroup(5, 'ИУ5-11Б', 30, 3)
    ]
    
    # Связи многие-ко-многим
    groups_kafedras = [
        GroupKafedra(1, 1),
        GroupKafedra(1, 2),
        GroupKafedra(2, 3),
        GroupKafedra(2, 4),
        GroupKafedra(3, 5),
        GroupKafedra(3, 1),
        GroupKafedra(1, 5)
    ]

    return groups, kafedras, groups_kafedras


def main():
    groups, kafedras, links = demo_data()
    print('Задание Б1')
    for row in query_b1(groups, kafedras):
        print(row)
    print('\nЗадание Б2')
    for row in query_b2(groups, kafedras):
        print(row)
    print('\nЗадание Б3')
    print(query_b3(groups, kafedras, links))


if __name__ == '__main__':
    main()
