"""标准学术研究：写入各时代 JSON 的 lit 字段（人物与事件）。在 trad.py 之后运行。"""
import json
D = '/mnt/project-files/史实网络/data/'
FILES = ['A-教父.json', 'B-修道.json', 'C-改革与教权.json', 'D-危机.json', 'E-改革前夜.json']
LIT = {
# 人物
'P_augustine': 'Peter Brown, Augustine of Hippo: A Biography (1967; 2000 增订版)',
'P_origen': 'Henri Crouzel, Origen (1985; 英译 1989)',
'P_athanasius': 'Timothy D. Barnes, Athanasius and Constantius (1993); David M. Gwynn, Athanasius of Alexandria (2012)',
'P_arius': 'Rowan Williams, Arius: Heresy and Tradition (1987; 2001 修订)',
'P_ambrose': 'Neil McLynn, Ambrose of Milan: Church and Court in a Christian Capital (1994)',
'P_jerome': 'J. N. D. Kelly, Jerome: His Life, Writings, and Controversies (1975)',
'P_chrysostom': 'J. N. D. Kelly, Golden Mouth (1995)',
'P_basil': 'Philip Rousseau, Basil of Caesarea (1994)',
'P_gregory': 'R. A. Markus, Gregory the Great and His World (1997)',
'P_cassian': 'Columba Stewart, Cassian the Monk (1998)',
'P_boethius': 'Henry Chadwick, Boethius: The Consolations of Music, Logic, Theology and Philosophy (1981)',
'P_dionysius': 'Andrew Louth, Denys the Areopagite (1989)',
'P_maximus': 'Andrew Louth, Maximus the Confessor (1996)',
'P_bede': 'George Hardin Brown, A Companion to Bede (2009)',
'P_alcuin': 'Donald Bullough, Alcuin: Achievement and Reputation (2004)',
'P_eriugena': 'Dermot Moran, The Philosophy of John Scottus Eriugena (1989)',
'P_gottschalk': 'Matthew Bryan Gillis, Heresy and Dissent in the Carolingian Empire: The Case of Gottschalk of Orbais (2017)',
'P_columbanus': 'Alexander O\'Hara, Jonas of Bobbio and the Legacy of Columbanus (2018)',
'P_hildebrand': 'H. E. J. Cowdrey, Pope Gregory VII, 1073–1085 (1998)',
'P_anselm': 'R. W. Southern, Saint Anselm: A Portrait in a Landscape (1990)',
'P_abelard': 'M. T. Clanchy, Abelard: A Medieval Life (1997)',
'P_bernard': 'Adriaan H. Bredero, Bernard of Clairvaux: Between Cult and History (1996)',
'P_lombard': 'Marcia L. Colish, Peter Lombard (1994)',
'P_gratian': 'Anders Winroth, The Making of Gratian\'s Decretum (2000)',
'P_hildegard': 'Barbara Newman, Sister of Wisdom (1987)',
'P_francis': 'Augustine Thompson, Francis of Assisi: A New Biography (2012)',
'P_aquinas': 'Jean-Pierre Torrell, Saint Thomas Aquinas, vol. 1: The Person and His Work (1993; 英译 1996)',
'P_joachim': 'Marjorie Reeves, The Influence of Prophecy in the Later Middle Ages (1969)',
'P_innocentIII': 'John C. Moore, Pope Innocent III (1160/61–1216): To Root Up and to Plant (2003)',
'P_ockham': 'Marilyn McCord Adams, William Ockham (1987)',
'P_eckhart': 'Bernard McGinn, The Mystical Thought of Meister Eckhart (2001)',
'P_wyclif': 'Stephen E. Lahey, John Wyclif (2009); Anne Hudson, The Premature Reformation (1988)',
'P_hus': 'Thomas A. Fudge, Jan Hus: Religious Reform and Social Revolution in Bohemia (2010)',
'P_gerson': 'Brian Patrick McGuire, Jean Gerson and the Last Medieval Reformation (2005)',
'P_erasmus': 'Cornelis Augustijn, Erasmus: His Life, Works, and Influence (1991)',
'P_luther': 'Heiko A. Oberman, Luther: Man between God and the Devil (1982; 英译 1989); Lyndal Roper, Martin Luther: Renegade and Prophet (2016)',
'P_savonarola': 'Donald Weinstein, Savonarola: The Rise and Fall of a Renaissance Prophet (2011)',
'P_ficino': 'Paul Oskar Kristeller, The Philosophy of Marsilio Ficino (1943)',
'P_palamas': 'John Meyendorff, A Study of Gregory Palamas (1959; 英译 1964)',
'P_bridget': 'Bridget Morris, St Birgitta of Sweden (1999)',
'P_catherine': 'F. Thomas Luongo, The Saintly Politics of Catherine of Siena (2006)',
'P_kramer': 'Hans Peter Broedel, The Malleus Maleficarum and the Construction of Witchcraft (2003)',
'P_hadewijch': 'Walter Simons, Cities of Ladies: Beguine Communities in the Medieval Low Countries (2001)',
'P_porete': 'Robert E. Lerner, The Heresy of the Free Spirit in the Later Middle Ages (1972)',
# 事件
'A016': 'Lewis Ayres, Nicaea and Its Legacy (2004); R. P. C. Hanson, The Search for the Christian Doctrine of God (1988)',
'A043': 'R. P. C. Hanson, The Search for the Christian Doctrine of God (1988)',
'A060': 'Brent D. Shaw, Sacred Violence: African Christians and Sectarian Hatred in the Age of Augustine (2011)',
'A073': 'Richard Price, Michael Gaddis 译注, The Acts of the Council of Chalcedon (2005)',
'A080': 'Andrew Louth, Denys the Areopagite (1989)',
'A087': 'Lester K. Little 编, Plague and the End of Antiquity (2007)',
'B029': 'Leslie Brubaker, John Haldon, Byzantium in the Iconoclast Era c. 680–850: A History (2011)（对 726/730 年说法的修正）',
'B038': 'Johannes Fried, Donation of Constantine and Constitutum Constantini (2007)',
'B069': 'Timothy Reuter, "The \'Imperial Church System\' of the Ottonian and Salian Rulers: A Reconsideration", JEH 33 (1982)',
'B070': 'Thomas Head, Richard Landes 编, The Peace of God (1992)',
'C009': 'Johannes Fried, Canossa: Entlarvung einer Legende (2012)（质疑传统叙述）',
'C014': 'Jonathan Riley-Smith, The First Crusade and the Idea of Crusading (1986)',
'C015': 'Robert Chazan, European Jewry and the First Crusade (1987)',
'C034': 'E. M. Rose, The Murder of William of Norwich (2015)',
'C058': 'Mark Gregory Pegg, A Most Holy War: The Albigensian Crusade and the Battle for Christendom (2008)',
'C067': 'Christine Caldwell Ames, Righteous Persecution: Inquisition, Dominicans, and Christianity in the Middle Ages (2009)',
'C092': 'Monique Zerner 编, L\'histoire du catharisme en discussion (2001)；Bernard Hamilton 主张文书可信',
'C073': 'Walter Simons, Cities of Ladies (2001)',
'D005': 'Malcolm Barber, The Trial of the Templars (1978; 2006 第二版)',
'D013': 'Emmanuel Le Roy Ladurie, Montaillou (1975)',
'D022': 'Ole J. Benedictow, The Black Death 1346–1353 (2004)（其高死亡率估计有争议）',
'D031': 'Walter Ullmann, The Origins of the Great Schism (1948)',
'D044': 'Brian Tierney, Foundations of the Conciliar Theory (1955)',
'D045': 'Thomas A. Fudge, The Trial of Jan Hus (2013)',
'D053': 'Joseph Gill, The Council of Florence (1959)',
'D201': 'John Meyendorff, A Study of Gregory Palamas (1959)',
'E021': 'Henry Kamen, The Spanish Inquisition: A Historical Revision (1997)',
'E025': 'Hans Peter Broedel, The Malleus Maleficarum and the Construction of Witchcraft (2003)',
'E036': 'Donald Weinstein, Savonarola (2011)',
'E058': 'Erwin Iserloh, Luthers Thesenanschlag: Tatsache oder Legende? (1966)（张贴之争）；Heiko Oberman, Luther (1982)',
}
import lit_2
LIT.update(lit_2.LIT)
if __name__ == '__main__':
    n = 0
    for f in FILES:
        x = json.load(open(D + f))
        for o in x['events'] + x['thinkers']:
            if o['id'] in LIT: o['lit'] = LIT[o['id']]; n += 1
        json.dump(x, open(D + f, 'w'), ensure_ascii=False, indent=1)
    print('lit', n, '/', len(LIT))
    assert n == len(LIT), '有 id 不存在'
