import json
from collections import Counter
from pathlib import Path

root = Path(__file__).parent
cards = json.loads((root / 'inventario.json').read_text())
# Índices do inventário congelado. Cada bloco corresponde a um alvo de estudo.
topics = {
    'Pares cranianos · mapa e emergência': """
        1701 1702 1703 1704 1009 1705 1706
        694 695 1166 746 754 755 1583 1585 1157 1576 1068 1577 2277
        1560 1587 1599 1603 1002 1608 1231 1232 1294 1491 1485
        1030 1503 1592 1594 1564 1563 931 963 965 964 866 859
    """,
    'Pares cranianos · passagens pelo crânio': """
        1575 1578 719 1581 1698 1700 1589 1590 1591 1593 1595
        1600 1601 1602 1565 1629 1571 1566 1501 1498
    """,
    'Pares cranianos · função e integração': """
        1011 1110 1111 1112 1114 1108 1624 1135 1144
        1617 1622 1621 1647 1638 1639 3113 3115
        1596 1597 1598 1649 1650 1651 1707 1708 1307 1265
        1665 1667 1669 1670 1627 1628 1604 1678 1605 1683 1688 1606
        1423 1609 1611 1523 3071 3073 3074 3075 1288 1432 1436
        1686 1690 1630 1692 1569 1367
    """,
    'Neuroanatomia · tronco e cerebelo': """
        906 915 731 706 708 709 764 720 721 733 734 955 956 967 968
        1728 1709 1711 1726 1735 1737 1743 1811
    """,
    'Neuroanatomia · diencéfalo, córtex e núcleos da base': """
        2127 2128 1919 1924 2132 2133 2100 2007 2105 2138 2139
        2182 2402 2449 2403 2228 2422 2437 2465 2480 2486
        2490 2498 2566 2567 2550 2552 2511 2569 2470
    """,
    'Neuroanatomia · irrigação, meninges e líquor': """
        2575 2577 2588 2593 2595 2578 2589 2766 2594 2604 2642 2763
        2786 2779 2791 2812 2887 2891 2892 2893 2908 2913
        2917 2940 2943 2944 2947 2948
    """,
}
out = []
for topic, indices in topics.items():
    for index in map(int, indices.split()):
        c = cards[index]
        assert c['queue'] in (0,-1) and c['type'] == 0 and not c['answers'] and not c['reps'] and not c['odid'], (index,c['queue'],c['answers'],c['reps'])
        assert c['flags'] & 7 != 1 and 'NEBLI::retirado' not in c['tags'], index
        out.append(dict(c, index=index, topic=topic))
assert len({c['id'] for c in out}) == len(out)
print('Total', len(out), 'suspensos',sum(c['queue']==-1 for c in out))
print(Counter(c['topic'] for c in out))
(root / 'selecao.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
