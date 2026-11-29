#!/usr/bin/env python3
"""Sutra, rebuilt in depth: "Where is work in your chart?" The 10th house (Wednesday 2 Dec 2026, 10 AM Toronto).

The thin version (specs/sutra-10th-house.json, "The 10th house: your work and your name") was paused on 23 Nov and stays in
Buffer drafts; this is its rebuild under rules_23nov, on the pattern of tools/post_rahu_ketu.py: one question on the cover;
what the 10th house is and its Sanskrit name; what Parashara reads from it; a worked example on Wednesday morning's sky
(the count from the rising sign, moving; the table of sign lords; who sits in the 10th and where its lord sits, moving);
Parashara's three tests; what was found; what it does not mean; your turn. Grid X post 6, so the cream look.

Engine (tools/sky.py: Swiss Ephemeris, Lahiri, mean node; rising sign from swe.houses_ex with the sidereal flag for Toronto
43.65 N, 79.38 W), run 28 Nov 2026, for Wed 2 Dec 2026 8:00 AM Toronto:
- Rising sign Scorpio 20.68 (Scorpio rises from about 6:20 to 8:45 AM that morning; 8:00 is well inside it). Sunrise 7:33 AM.
- Sun Scorpio 16.12, Moon Virgo 1.92, Mars Leo 8.26, Mercury Scorpio 0.06, Jupiter Leo 2.61, Venus Libra 4.65,
  Saturn Pisces 13.76 (retrograde), Rahu Aquarius 0.17, Ketu Leo 0.17.
- Mercury, Rahu and Ketu are within 1.5 degrees of a sign edge (Mercury entered Scorpio at 6:58 AM; the nodes change signs
  Sat 5 Dec 12:03 PM): the wheel puts them on the line between two signs and the reading leaves them out.
- Counted in whole signs from Scorpio, the 10th house is Leo. Mars and Jupiter are in it. Its lord the Sun is in Scorpio,
  house 1. Mars, lord of Scorpio, is in the 10th: the two lords sit in each other's houses.
- The point of the sky due south and highest (the midheaven) was Virgo 13.4 at that minute, so the slides do not say that
  the 10th sign is the sign overhead.

Sources, opened 28 Nov 2026:
- Brihat Parashara Hora Shastra, English text with R. Santhanam's notes (archive.org, ParasharaHoraSastra):
  11.11: royalty (authority), place, profession (livelihood), honour, father, living in foreign lands and debts are to be
  understood from the 10th. Ch. 21 (effects of the 10th house): 21.2: its lord strong, exalted or in its own sign or
  navamsa: extreme paternal happiness, fame, good deeds; 21.3: its lord without strength: obstructions in work;
  21.4: its lord with a benefic or in an auspicious house: gains through royal patronage and business, otherwise the
  opposite; 21.22: told in brief, the rest to be judged from the relation of the lords of the 1st and the 10th.
  Ch. 4, slokas 6 to 24: the lord of each sign. 7.33 to 36: the kendras are the 1st, 4th, 7th and 10th houses.
  3.11: benefics are Jupiter, Venus, the waxing Moon and Mercury not joined with a malefic.
- The same chapter 21 in Sanskrit with an English rendering (enjoylearningsanskrit.com, scriptures/parashara/chapter-21),
  cross-read for verses 1 to 4 and 22: "the house of action (karma)", "gain in government affairs and trade".
Sutram's own reading, labelled: the small labels on slide 3; the last line of "Work, in this chart"; "an empty 10th is
common, then its lord tells the story" (the chapter itself judges the house through its lord).
Whole-sign houses are Sutram's house system throughout; slide 9 says that others measure by degrees.

    python3 tools/post_tenth_house.py        # writes specs/, captions/, x-drafts/
    python3 tools/render_look.py specs/sutra-10th-house-work.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'sutra-10th-house-work'
SKY = dict(Sun=226.12, Moon=151.92, Mars=128.26, Mercury=210.06, Jupiter=122.61, Venus=184.65, Saturn=343.76, Rahu=300.17, Ketu=120.17)
LORDS = [('Aries', 'Mars'), ('Taurus', 'Venus'), ('Gemini', 'Mercury'), ('Cancer', 'The Moon'), ('Leo', 'The Sun'), ('Virgo', 'Mercury'),
         ('Libra', 'Venus'), ('Scorpio', 'Mars'), ('Sagittarius', 'Jupiter'), ('Capricorn', 'Saturn'), ('Aquarius', 'Saturn'), ('Pisces', 'Jupiter')]
COUNT = dict(kind='zodiac', count_from=7, good=[10], lit=[4], rising=True, node_at=18, mode='count')

SPEC = dict(id=PID, look='day', kicker='Sutra · The 10th house', slides=[
    dict(type='cover', art=dict(COUNT, size=600), title='Where is work\nin your chart?', titlesize=98,
         subtitle='The 10th house, step by step', subsize=46),
    dict(type='text', label='What it is', title='The house of\nwhat you do', titlesize=88,
         body=['Your rising sign is the sign that was coming up in the east when you were born. It is house 1.',
               'Count the signs in order from it. The tenth is your 10th house.',
               'Parashara calls it karma bhava (KAR\u2011ma BHAA\u2011va): the house of action.'], bodysize=37,
         note='Brihat Parashara Hora Shastra, ch. 21'),
    dict(type='grid', cols=2, cellsize=52, celllab=20, cellpad=24, label='Parashara · verse 11.11', title='What he reads\nfrom it', titlesize=84,
         cells=[['your say', 'Authority', ''], ['your position', 'Place', ''], ['your living', 'Livelihood', ''],
                ['your name', 'Honour', ''], ['also', 'The father', ''], ['also', 'Life abroad, debts', '']],
         note='Brihat Parashara Hora Shastra 11.11 · the small labels are Sutram’s'),
    dict(type='text', art=dict(COUNT, size=590), motion='still', label='Example · Wednesday 2 December, 8 AM, Toronto',
         title='Step 1 · count ten signs', titlesize=70,
         body=['Scorpio was rising, so Scorpio is house 1. Count on in order: Leo is the 10th.'], bodysize=36,
         note='Whole signs: each sign is one house'),
    dict(type='grid', cols=3, cellsize=40, celllab=19, cellpad=16, label='Step 2 · find its lord', title='Who rules your\n10th sign?', titlesize=80,
         cells=[[s, l, '', s == 'Leo'] for s, l in LORDS], closing='In the example the 10th is Leo. Its lord is the Sun.', closingsize=38,
         note='Brihat Parashara Hora Shastra, ch. 4'),
    dict(type='text', art=dict(kind='sky', size=610, grahas=SKY, mode='asks',
                               marks=[[7, 'house 1', []], [4, 'the 10th', ['Mars', 'Jupiter']], [7, '', ['Sun']]]),
         motion='still', label='Step 3 · who sits there, where its lord sits', title='Read the 10th', titlesize=74,
         closing='Mars and Jupiter sit in the 10th. Its lord, the Sun, sits in house 1.', closingsize=38,
         note='Su Sun · Mo Moon · Ma Mars · Me Mercury · Ju Jupiter · Ve Venus · Sa Saturn · Ra Rahu · Ke Ketu · dashed: between two signs'),
    dict(type='stack', label='Parashara · chapter 21', title='Three things to check', titlesize=82, linesize=36,
         items=[['Is its lord strong?', 'Exalted or in its own sign: fame, good deeds, joy from the father'],
                ['Is its lord weak?', 'Work meets obstacles'],
                ['Is its lord well placed?', 'With a helpful graha, or in a good house: gain through government and trade']],
         body=['Then judge the rest from how the lord of house 1 and the lord of the 10th stand to each other.'], bodysize=34,
         note='Brihat Parashara Hora Shastra 21.2, 21.3, 21.4, 21.22'),
    dict(type='stack', label='What we found', title='Work, in this chart', titlesize=84, linesize=36,
         items=[['The 10th house', 'Leo, with Mars and Jupiter in it'],
                ['Its lord', 'The Sun, in house 1, one of the four corner houses (1, 4, 7, 10)'],
                ['The two lords', 'Mars rules house 1 and sits in the 10th. The Sun rules the 10th and sits in house 1.']],
         closing='Sutram’s reading: the two lords have traded places, so the person and the work are tied together', closingsize=37,
         note='Corner houses (kendra): BPHS 7.33 to 36 · Mercury and Ketu are on a line, so they are left out'),
    dict(type='stack', label='What it does not mean', title='Read it wisely', titlesize=84, linesize=36,
         items=[['More than a job', 'Parashara reads honour, authority and the father from the same house.'],
                ['An empty 10th is common', 'Many charts have no graha there. Then its lord tells the story.'],
                ['Counting differs', 'Some astrologers measure houses in degrees from the rising point. This post counts whole signs.']],
         note='The second card is Sutram’s reading'),
    dict(type='rows', label='Your turn', title='Check your own chart', titlesize=80,
         items=[['1', 'Find your rising sign: ask your chart at asksutram.com'],
                ['2', 'Count ten signs from it. That is your 10th house'],
                ['3', 'Note any grahas in that sign'],
                ['4', 'Find its lord in the table, then the house that lord sits in']],
         closing='Ask what your 10th house says about your work at asksutram.com', closingsize=38, note='Weekly newsletter · sutram.ca/newsletter'),
])

CAPTION = """Where is work in your chart?

Start with your rising sign: the sign that was coming up in the east when you were born. It is house 1. Count the signs in order from it, and the tenth is your 10th house.

Parashara, the sage of the Brihat Parashara Hora Shastra, calls it karma bhava (KAR-ma BHAA-va), the house of action. From it he reads authority, place, livelihood, honour and the father, and also life abroad and debts (verse 11.11). So it is your work and the name your work earns.

How to read it, in three steps.
1. Count ten signs from your rising sign.
2. Find the lord of that sign: Aries and Scorpio Mars, Taurus and Libra Venus, Gemini and Virgo Mercury, Cancer the Moon, Leo the Sun, Sagittarius and Pisces Jupiter, Capricorn and Aquarius Saturn (chapter 4).
3. Note which grahas sit in the 10th, and which house its lord sits in.

Then Parashara's tests (chapter 21). Is the lord strong, exalted or in its own sign? Fame, good deeds, joy from the father. Is it weak? Work meets obstacles. Is it with a helpful graha or in a good house? Gain through government and trade. For the rest, he says to judge how the lord of house 1 and the lord of the 10th stand to each other.

Watch it work on Wednesday's sky at 8 AM in Toronto. Scorpio was rising, so the 10th is Leo. Mars and Jupiter sit in it. Its lord, the Sun, sits in house 1, one of the four corner houses. And Mars, lord of house 1, sits in the 10th. Sutram's reading: the two lords have traded places, so the person and the work are tied together.

What it does not mean. An empty 10th is common; then its lord tells the story. And some astrologers measure houses in degrees from the rising point, while this post counts whole signs.

What would you like your work to be known for? Tell us in the comments.

Ask what your 10th house says about your work at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#10thhouse #career #jyotish #vedicastrology #sutram
"""

X = """Where is work in your chart? The 10th house: count ten signs from your rising sign.

Parashara reads authority, livelihood and honour from it, and judges it by its lord (Brihat Parashara Hora Shastra 11.11, ch. 21).

asksutram.com
sutram.ca/newsletter
"""
X_SLIDES = [1, 3, 7, 10]

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    open(os.path.join(REPO, 'x-drafts', f'{PID}-x.txt'), 'w').write(X)
    c = CAPTION.strip(); n = len(c) + c.count('\n')
    xw = len(X.strip()) - len('asksutram.com') - len('sutram.ca/newsletter') + 2 * 23
    print(PID, len(SPEC['slides']), 'slides;', len(c), 'caption chars,', n, 'as Buffer counts;', xw, 'X chars as X counts them')
    assert n <= 2200 and xw <= 280 and len(SPEC['slides']) <= 10
