#!/usr/bin/env python3
"""Chart signs, the first of the series: "Which grahas point to work in tech and screens?" (Wed 9 Dec 2026, 10 AM Toronto).

Sumant, Tue 1 Dec 2026 11:05 AM Toronto, with four screenshots of another page's carousel ("15 rare Jyotish secrets that
predict your life with 99% accuracy": Saturn and Ketu, walk away from the first career; 11th lord with Rahu, hidden
jealousy; and so on): "I wanna more or less make these kind of things, these combination, these observations ... results
and predictions based on the latest modern realities and practical implications. So make sure that most of the posts are
around that." He then picked the lineup "3 chart-sign days": Mon, Wed and Fri are chart signs, Thu and Sat Wisdom, Sun the
week ahead; the Nadi lesson, Sutra and The Thread stop as separate series (plan/state.json rules_1dec).

The Sutram version of that format: every combination is a rule the Nadi bank holds as checked (claude/nadi-thread/sutras.jsonl
in the Jyotish Business project), with its book and page; "the threads" are the same book's table of what each graha stands
for, so the reader sees why the book says it; the reading for today is labelled Sutram's; no accuracy numbers, no promises.
The standard of rules_23nov holds: one question on the cover, how to read it from zero, a worked example (an example chart,
made up and labelled), how to check your own chart, what it does not mean, at most 10 slides.

Bank rows used (all status checked; S06 = Prof. R. G. Rao, Fundamentals of Rao's System of Nadi Astrology, enlarged
edition, grade A; S08 = Jitender Kumar, 100 Nadi Sutras Vol 2, grade A; S02 = Jitender Kumar, Nadi Jyotisha Vol 1, grade A):
- How to read: NADI-M-1283 Saturn alone signifies profession; no other graha does (S06 pp. 98 to 99). NADI-T-004 grahas in
  the 2nd, 5th, 7th or 9th sign from Saturn are the primary concern when Saturn is read for profession (S06 direction page in
  the front matter). NADI-T-034 two grahas in signs of one direction count as conjoined (S06 p. 53). NADI-T-021 grahas 5th and
  9th from each other share the same elemental nature and influence each other at 75 percent (S02 p. 13). NADI-T-017 grahas
  in one sign at 75 to 100 percent (S02 p. 19).
- Sign 1: NADI-M-1104 Saturn joined with Mercury and Rahu: trade in plastic goods, or software (S06 ch. 19, p. 60);
  NADI-M-998 Mercury, Saturn and Rahu together: knowledge connected with film, computers and photography (S06 ch. 18, p. 51).
- Sign 2: NADI-M-947 Saturn joined with the Moon and Rahu: arts, films, and computer or travel aids (S06 ch. 19, p. 58);
  NADI-M-969 the Moon joined with Saturn and Rahu: films, through chaya (shadow), or magic or drama (S06 ch. 19, p. 69).
- Sign 3: NADI-M-925 Saturn joined with Ketu and Mars: draughtsmanship and electrical or electronic work (S06 ch. 19, p. 64).
- Sign 4: NADI-M-965 Saturn joined with Mars and Mercury: multiplication and calculation, or a mediator in disputes (S06
  ch. 19, p. 58); NADI-M-968 Mercury joined with Saturn and Mars: accounts and calculations (S06 ch. 19, p. 71).
- Sign 5: NADI-M-289 Mercury and Rahu joined in one sign or by an aspect the page does not name: name and fame (S06 ch. 14,
  p. 32).
- The threads, Rao's karakatwa table (S06 ch. 7, p. 15): Saturn profession (NADI-M-014), Mercury knowledge (074) and
  business (072), Rahu illusion (626) and bigness (106), the Moon changes (042), Ketu wire (097) and wireless (083), Mars
  electricity (099). Also Mars power, energy and speed (NADI-M-401, S06 p. 30); the Moon the mind (NADI-M-629, S08 sutra 69,
  p. 50); Mercury writing (NADI-M-826, S08 sutra 77, p. 55); Rahu vastness (NADI-M-159, S02 p. 34).
Left out on purpose: NADI-M-1020 (Saturn and Rahu: photography and darkrooms) and NADI-M-1065 (film direction), whose page
prints labels and results in separate runs, paired by order; NADI-M-979 (wireless and broadcasting), whose order-of-signs
condition takes a slide of its own.
Sutram's own reading, labelled on every slide that has one: each "Sutram's reading for 2026" line, and "a tie in one sign
counts most" on slide 9 (from the strengths above). The example chart on slide 3 is made up: three grahas set in the middle
of their signs (Saturn Capricorn 15, Mercury Taurus 15, Rahu Virgo 15), no person's chart and no engine values.

    python3 tools/post_signs_tech.py          # writes specs/, captions/, x-drafts/
    python3 tools/render_look.py specs/signs-tech-screens.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'signs-tech-screens'
RAO = "R. G. Rao, Fundamentals of Rao's System of Nadi Astrology"


def orbs(*names, r=None):
    size = {'saturn': 40, 'mercury': 30, 'rahu': 36, 'ketu': 36, 'moon': 34, 'mars': 31, 'sun': 40, 'jupiter': 40, 'venus': 34}
    return [{'kind': n, 'r': (r or size[n])} | ({'rings': False} if n == 'sun' else {}) for n in names]


def sign(n, names, title, book, threads, today, note, label=None):
    return {'type': 'stack', 'orbs': orbs(*names), 'orbgap': 26, 'label': label or f'Chart sign {n}', 'title': title, 'titlesize': 76,
            'linesize': 40, 'items': [['The book', book], ['The threads', threads]],
            'closing': f'Sutram’s reading for 2026: {today}', 'closingsize': 44, 'note': note}


SLIDES = [
    {'type': 'cover', 'orbs': [{'kind': 'saturn', 'r': 70}, {'kind': 'mercury', 'r': 50}, {'kind': 'rahu', 'r': 60}],
     'orbgap': 40, 'title': 'Which grahas point\nto work in tech\nand screens?', 'titlesize': 96,
     'subtitle': 'Five combinations from a Nadi book, read for 2026', 'subsize': 44},
    {'type': 'text', 'orbs': [{'kind': 'saturn', 'r': 54}], 'label': 'How to read them', 'title': 'Start from Saturn', 'titlesize': 88,
     'body': ['In Nadi astrology, Saturn stands for your work. R. G. Rao goes further: Saturn alone signifies profession.',
              'The grahas joined to Saturn tell what kind of work.',
              'Joined means in Saturn’s sign, or in the 5th or 9th sign from it, which share its element. The 2nd and 7th from Saturn count too.'],
     'bodysize': 37, 'note': f'{RAO}, pp. 98 to 99, p. 53 and the direction page · J. Kumar, Nadi Jyotisha, p. 13'},
    {'type': 'text', 'art': {'kind': 'sky', 'size': 600, 'grahas': {'Saturn': 285.0, 'Mercury': 45.0, 'Rahu': 165.0}, 'mode': 'asks',
                             'marks': [[9, 'Saturn’s sign', ['Saturn']], [1, '5th', ['Mercury']], [5, '9th', ['Rahu']]]},
     'motion': 'still', 'label': 'Example chart · made up', 'title': 'Step by step', 'titlesize': 74,
     'closing': 'Saturn sits in Capricorn. Count on: Mercury is 5th, Rahu 9th. All earth signs, so both are joined. This chart has sign 1.',
     'closingsize': 37, 'note': 'Sa Saturn · Me Mercury · Ra Rahu · only these three are drawn'},
    sign(1, ('saturn', 'mercury', 'rahu'), 'Saturn + Mercury + Rahu',
         'Software, or trade in plastic goods. Knowledge of film, computers and photography.',
         'Saturn is work. Mercury is knowledge and business. Rahu is illusion and bigness.',
         'coding, apps, AI tools, digital products', f'{RAO}, ch. 19, p. 60 and ch. 18, p. 51 · the threads: his table, p. 15'),
    sign(2, ('saturn', 'moon', 'rahu'), 'Saturn + Moon + Rahu',
         'Arts, films, and computer or travel aids. Elsewhere: films, magic or drama.',
         'Saturn is work. The Moon is change and the mind. Rahu is illusion.',
         'video, streaming, animation, games, travel apps',
         f'{RAO}, ch. 19, pp. 58 and 69 · the threads: p. 15; J. Kumar, 100 Nadi Sutras Vol 2, p. 50'),
    sign(3, ('saturn', 'ketu', 'mars'), 'Saturn + Ketu + Mars',
         'Draughtsmanship, and electrical or electronic work.',
         'Saturn is work. Ketu is wire and wireless. Mars is electricity.',
         'hardware, chips, electric vehicles, robotics, design software', f'{RAO}, ch. 19, p. 64 · the threads: his table, p. 15'),
    sign(4, ('saturn', 'mercury', 'mars'), 'Saturn + Mercury + Mars',
         'Multiplication and calculation, or a mediator in disputes. Elsewhere: accounts and calculations.',
         'Saturn is work. Mercury is knowledge and business. Mars is power and speed.',
         'data, analytics, finance, negotiation', f'{RAO}, ch. 19, pp. 58 and 71 · the threads: pp. 15 and 30'),
    sign(5, ('mercury', 'rahu'), 'Mercury + Rahu',
         'Together they bring name and fame.',
         'Mercury is knowledge and writing. Rahu is bigness and vastness.',
         'an audience online, through posts, videos or a podcast',
         f'{RAO}, ch. 14, p. 32: in one sign, or by an aspect the page does not name · the threads: p. 15; J. Kumar, 100 Nadi Sutras Vol 2, p. 55; Nadi Jyotisha, p. 34',
         label='Chart sign 5 · with or without Saturn'),
    {'type': 'stack', 'label': 'What it does not mean', 'title': 'Read it wisely', 'titlesize': 84, 'linesize': 36,
     'items': [['Joined is wide', 'Many charts hold two or three of these. A tie in one sign counts most.'],
               ['It shows a leaning', 'Timing, effort and the rest of the chart shape what happens.'],
               ['Whose words', 'The book lines are R. G. Rao’s. Each 2026 reading is Sutram’s.']],
     'note': 'One sign: 75 to 100 percent; 5th and 9th: 75 percent (J. Kumar, Nadi Jyotisha, pp. 13 and 19)'},
    {'type': 'rows', 'label': 'Your turn', 'title': 'Check your own chart', 'titlesize': 80,
     'items': [['1', 'Find the sign your Saturn sits in: ask your chart at asksutram.com'],
               ['2', 'Note any grahas in that sign, and in the 5th and 9th signs from it'],
               ['3', 'Then look at the 2nd and the 7th from Saturn'],
               ['4', 'Match them to the five signs here']],
     'closing': 'Which one did you find? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SPEC = {'id': PID, 'look': 'day', 'kicker': 'Chart signs · Tech and screens', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES}

CAPTION = """Which grahas point to work in tech and screens?

In Nadi astrology, your work is read from Saturn. R. G. Rao, in Fundamentals of Rao's System of Nadi Astrology, says Saturn alone signifies profession (pp. 98 to 99). The grahas joined to Saturn tell what kind of work.

Joined means in Saturn's own sign, or in the 5th or 9th sign from it. Those signs share Saturn's element, and J. Kumar (Nadi Jyotisha, p. 13) gives that tie 75 percent strength. Rao also reads the 2nd and 7th from Saturn for work.

Five combinations from Rao's lists. The threads come from his table of what each graha stands for (p. 15). The reading for today is ours.

1. Saturn + Mercury + Rahu: software, or trade in plastic goods; knowledge of film, computers and photography (pp. 60 and 51). Mercury is knowledge, Rahu illusion. Sutram's reading: coding, apps, AI tools, digital products
2. Saturn + Moon + Rahu: arts, films, and computer or travel aids (p. 58). The Moon is change. Sutram's reading: video, streaming, animation, games, travel apps
3. Saturn + Ketu + Mars: draughtsmanship, and electrical or electronic work (p. 64). Ketu is wire and wireless, Mars electricity. Sutram's reading: hardware, chips, electric vehicles, robotics
4. Saturn + Mercury + Mars: calculation, accounts, or a mediator in disputes (pp. 58 and 71). Sutram's reading: data, analytics, finance, negotiation
5. Mercury + Rahu, with or without Saturn: name and fame (p. 32). Rahu is bigness. Sutram's reading: an audience online

How to check yours. Find the sign your Saturn sits in. Note the grahas in that sign and in the 5th and 9th from it, then the 2nd and 7th. Match them to the five.

What it does not mean. Joined is wide, so many charts hold two or three of these, and a tie in one sign counts most. A combination shows a leaning. Timing, effort and the rest of the chart shape what happens.

Which of the five did you find in your chart? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#nadiastrology #career #jyotish #vedicastrology #sutram"""

X = """Which grahas point to work in tech and screens? Nadi astrology reads work from Saturn and the grahas joined to it.

Saturn + Mercury + Rahu: software (R. G. Rao, p. 60). Saturn + Ketu + Mars: electronic work (p. 64).

asksutram.com
sutram.ca/newsletter"""

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    open(os.path.join(REPO, 'x-drafts', f'{PID}-x.txt'), 'w').write(X)
    print(PID, 'spec, caption and X text written')
