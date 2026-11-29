#!/usr/bin/env python3
"""Week ahead for 7 to 13 Dec 2026: Saturn turns forward (Sunday 6 Dec, 6:30 PM Toronto).

Made under rules_23nov on the pattern of tools/post_rahu_ketu.py. The week holds three events (new Moon Tue 8 Dec, Saturn
forward Thu 10 Dec, Jupiter backward Sat 12 Dec); the post is built on the biggest, Saturn's turn after four and a half
months, and gives the other two one slide. One question on the cover; what happens and when; why a graha seems to walk
backward (the loop, moving); what the Nadi books say about standing still and walking backward; the count from a Moon
sign (moving); the twelve Moon signs; also this week; what it does not mean; your turn. Grid X post 8, so the night look.

Engine (tools/sky.py: Swiss Ephemeris, Lahiri, mean node, Toronto time), run 28 Nov 2026:
- Saturn entered Pisces Sat 29 Mar 2025. It first reached Pisces 13.69 on Mon 20 Apr 2026, turned backward Sun 26 Jul 2026
  at Pisces 20.52, turns forward Thu 10 Dec 2026 7:29 PM at Pisces 13.69 (the slides say about 7:30 PM), is back at
  20.52 on Mon 15 Mar 2027 and enters Aries Wed 2 Jun 2027 7:58 PM. So it crosses 13.7 to 20.5 of Pisces three times.
- Its speed is under 0.01 degrees a day from 5 to 15 Dec (11 days); at full speed it moves about 0.1 a day.
- Jupiter entered Leo Sat 31 Oct 2026, turns backward Sat 12 Dec 7:30 PM at Leo 2.79, goes back into Cancer Sun 24 Jan
  2027, turns forward Tue 13 Apr 2027 at Cancer 22.75 and re-enters Leo Fri 25 Jun 2027.
- New Moon Tue 8 Dec 7:51 PM at Scorpio 22.71 (about 8 PM). The Moon enters Scorpio Sun 6 Dec 10:50 PM, Sagittarius
  Wed 9 Dec 10:40 AM, Capricorn Fri 11 Dec 11:30 PM.
- All week: Sun and Mercury in Scorpio, Venus in Libra, Mars and Jupiter in Leo, Saturn in Pisces, each more than 2.5
  degrees inside its sign. Rahu is at Capricorn 29.6 to 29.9, on the edge, and is not shown.
- Pisces counted from each Moon sign: Aries 12th, Taurus 11th, Gemini 10th, Cancer 9th, Leo 8th, Virgo 7th, Libra 6th,
  Scorpio 5th, Sagittarius 4th, Capricorn 3rd, Aquarius 2nd, Pisces 1st (checked by the assert below).

Sources:
- Phaladeepika 26.22 to 23 (verse text and house list read at siva.sh/phaladeepika/26/21-25, opened 28 Nov 2026; the
  same chapter in V. Subrahmanya Sastri's translation was used for 26.24 on 24 Nov): Saturn's transit from the Janma
  Rasi (Moon sign) is good in the 3rd (position, helpers, money), the 6th (happiness all round) and the 11th (happiness,
  wealth, honour); the other nine are given losses, illness and sorrow. No health or death words go on the slides; the
  nine are called "harder".
- The Nadi rule bank (claude/nadi-thread/sutras.jsonl, rows held as checked; books opened 13 and 14 Nov 2026):
  Jitender Kumar, Nadi Jyotisha (S02): ch. 3, p. 19: a graha is stationary when it turns from direct to retrograde or
  back and seems to stand still, and that is a key factor in how strongly it influences other grahas (NADI-C-023);
  ch. 4, p. 22: a retrograde graha brings the fruits of past actions quickly (NADI-C-030); ch. 4, pp. 21 to 22: a birth
  graha between the degrees where the backward walk starts and ends is more prone to its results (NADI-W-013).
  R. G. Rao, Fundamentals of Rao's System of Nadi Astrology (S06), ch. 12, p. 27: a retrograde graha also aspects the
  sign behind it, with half its strength (NADI-T-003); ch. 7, p. 15: Saturn stands for profession (M-014), a sincere
  worker (M-008), slowness (M-112).
  Jitender Kumar, 100 Nadi Sutras, vol. 2 (S08), p. 29: with Saturn retrograde, goals left idle come back to be tried
  again (NADI-M-805); sutra 5, p. 11: a graha walking backward stays longer in a sign (NADI-C-074).
- Why a graha seems to walk backward (Earth overtakes it on the inside track) is plain astronomy.
Sutram's own reading, labelled: "the review ends and the slow work moves on"; each Moon sign's line (the house's matters
moving again); "finish with Saturn, review with Jupiter"; a harder house asks for care.

    python3 tools/post_saturn_forward.py        # writes specs/, captions/, x-drafts/
    python3 tools/render_look.py specs/week-2026-12-06-saturn.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'week-2026-12-06-saturn'

# each Moon sign: (Saturn's house, what moves again), house areas as in the week-ahead posts
SIGNS = [('Aries', 12, 'plans abroad, old expenses'), ('Taurus', 11, 'delayed gains, group plans'), ('Gemini', 10, 'a stalled work goal'),
         ('Cancer', 9, 'travel, study, paperwork'), ('Leo', 8, 'shared money, old debts'), ('Virgo', 7, 'a partnership decision'),
         ('Libra', 6, 'daily work, a long dispute'), ('Scorpio', 5, 'a creative or study project'), ('Sagittarius', 4, 'home and property matters'),
         ('Capricorn', 3, 'your own effort, a skill'), ('Aquarius', 2, 'money plans, savings'), ('Pisces', 1, 'your own direction')]
GOOD = (3, 6, 11)   # Phaladeepika 26.22 to 23, from the Moon
ORD = lambda n: f'{n}{"st" if n == 1 else "nd" if n == 2 else "rd" if n == 3 else "th"}'
for k, (s, h, _x) in enumerate(SIGNS):   # Pisces is sign 11, counted from each Moon sign
    assert h == (11 - k) % 12 + 1, s
cell = lambda s, h, line: [f'{s} Moon', f'Saturn in your {ORD(h)}', f'Moving again: {line}', h in GOOD]
GRID = dict(type='grid', cols=2, cellsize=42, celltext=29, celllab=19, cellpad=22,
            note='Gold: a good house for Saturn, Phaladeepika 26.22 to 23 · the lines are Sutram’s reading')

SPEC = dict(id=PID, look='night', kicker='Week ahead · 7 to 13 December', slides=[
    dict(type='cover', orbs=[dict(kind='saturn', r=120)], title='Saturn turns\nforward', titlesize=112,
         subtitle='Thursday 10 December · what moves again for you', subsize=42),
    dict(type='stack', label='What happens', title='It stops, then\nwalks on', titlesize=84, linesize=39,
         items=[['26 July to 10 December', 'Saturn walked backward in Pisces'],
                ['Thursday 10 December, about 7:30 PM', 'It stands still, then turns forward'],
                ['Until 2 June 2027', 'Forward through the rest of Pisces, then into Aries']],
         body=['In R. G. Rao’s Nadi table Saturn stands for profession, the sincere worker and slowness.'], bodysize=34,
         note='Times for Toronto · Rao, Fundamentals of Rao’s System of Nadi Astrology, ch. 7'),
    dict(type='text', art=dict(kind='loop', size=930, mode='turn'), motion='still', label='Why it seems to walk backward', title='We overtake it', titlesize=84,
         body=['Earth circles the Sun on the inside track, faster than Saturn. As we pass, Saturn seems to slide back against the stars, like a slower car when you overtake it.'],
         bodysize=34, closing='It crossed the same stretch of Pisces three times', closingsize=40, note='Plain astronomy · degrees of Pisces'),
    dict(type='stack', label='What the Nadi books say', title='Still, then\nforward', titlesize=84, linesize=36,
         items=[['A graha standing still', 'Its stillness decides how strongly it acts on the others.'],
                ['A graha walking backward', 'It brings the results of past actions quickly, and it also looks into the sign behind it.'],
                ['Saturn walking backward', 'Goals left idle come back to be tried again.']],
         closing='Sutram’s reading: on Thursday the review ends and the slow work moves on', closingsize=38,
         note='J. Kumar, Nadi Jyotisha, ch. 3 and 4 · 100 Nadi Sutras, p. 29 · Rao, Fundamentals, ch. 12'),
    dict(type='text', art=dict(kind='zodiac', size=600, count_from=1, good=list(GOOD), lit=[11], moon=True, mode='count'),
         motion='still', label='Find your house', title='Count from your Moon', titlesize=78,
         body=['Your Moon sign is the sign the Moon was in at your birth. Call it 1 and count on to Pisces. Taurus Moon: Pisces is the 11th.'],
         bodysize=33, closing='Ringed: Saturn’s good houses, 3rd, 6th, 11th', closingsize=36, note='Phaladeepika 26.22 to 23'),
    dict(GRID, label='Your Moon sign · from Thursday', title='Aries to Virgo', cells=[cell(*x) for x in SIGNS[:6]]),
    dict(GRID, label='Your Moon sign · from Thursday', title='Libra to Pisces', cells=[cell(*x) for x in SIGNS[6:]]),
    dict(type='stack', label='Also this week', title='Two more turns', titlesize=84, linesize=38,
         items=[['Tuesday 8 December, about 8 PM', 'New Moon in Scorpio: the Sun and Moon meet'],
                ['Saturday 12 December, about 7:30 PM', 'Jupiter stands still in Leo and turns backward, until 13 April'],
                ['Sutram’s reading', 'Finish with Saturn, review with Jupiter']],
         note='Times for Toronto'),
    dict(type='stack', label='What it does not mean', title='Read it wisely', titlesize=82, linesize=37,
         items=[['Not one day', 'Saturn barely moves from 5 to 15 December. The change builds slowly.'],
                ['Not your whole chart', 'Your rising sign, your dasha (the graha period you are in) and your birth grahas change the picture.'],
                ['Not fixed fate', 'A harder house asks for care in that part of life.']],
         note='Sutram’s reading'),
    dict(type='rows', label='Your turn', title='Check your own chart', titlesize=80,
         items=[['1', 'Find your Moon sign: ask your chart at asksutram.com'],
                ['2', 'Count from it to Pisces: that house is where Saturn works'],
                ['3', 'Look for birth grahas between 13° and 21° of Pisces: Saturn crosses them three times']],
         closing='Ask what Saturn’s turn means for you at asksutram.com', closingsize=40, note='Weekly newsletter · sutram.ca/newsletter'),
])

CAPTION = """Saturn turns forward on Thursday

Since 26 July Saturn has walked backward in Pisces. On Thursday 10 December, about 7:30 PM in Toronto, it stands still and turns forward, and it keeps going until it leaves Pisces for Aries on 2 June 2027.

Why does a graha walk backward at all? It does not. Earth circles the Sun on the inside track, faster than Saturn. As we overtake it, Saturn seems to slide back against the stars, like a slower car when you pass it. So it crossed the same stretch of Pisces, 13.7 to 20.5 degrees, three times: forward from April, backward from July, forward again until March.

What the Nadi books say. A graha that stands still: its stillness decides how strongly it acts on the others (Jitender Kumar, Nadi Jyotisha, chapter 3). A graha walking backward brings the results of past actions quickly (chapter 4), and it also looks into the sign behind it (R. G. Rao, Fundamentals of Rao's System of Nadi Astrology, chapter 12). With Saturn walking backward, goals left idle come back to be tried again (Kumar, 100 Nadi Sutras). In Rao's table Saturn stands for profession, the sincere worker and slowness. Sutram's reading: on Thursday the review ends and the slow work moves on.

To read it for yourself, count from your Moon sign as house 1 to Pisces. Phaladeepika (26.22 to 23) counts Saturn's 3rd, 6th and 11th from the Moon as good, with position, happiness and gain, and the other nine as harder. For Capricorn, Libra and Taurus Moons, Pisces is one of those three. Sutram reads a harder house as a call for care in that part of life.

Also this week: a new Moon in Scorpio on Tuesday about 8 PM, and on Saturday about 7:30 PM Jupiter stands still in Leo and turns backward, until 13 April. Finish with Saturn, review with Jupiter.

It does not happen in a day, because Saturn barely moves from 5 to 15 December.

Which house does Saturn wake up for you? Tell us in the comments.

Ask what Saturn's turn means for you at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#saturn #shani #jyotish #vedicastrology #sutram
"""

X = """Saturn turns forward on Thursday 10 December, after walking backward in Pisces since July.

Count from your Moon sign to Pisces. Phaladeepika 26.22-23 counts Saturn's 3rd, 6th and 11th as good houses.

asksutram.com
sutram.ca/newsletter
"""
X_SLIDES = [1, 5, 6, 7]

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    open(os.path.join(REPO, 'x-drafts', f'{PID}-x.txt'), 'w').write(X)
    c = CAPTION.strip(); n = len(c) + c.count('\n')
    xw = len(X.strip()) - len('asksutram.com') - len('sutram.ca/newsletter') + 2 * 23
    print(PID, len(SPEC['slides']), 'slides;', len(c), 'caption chars,', n, 'as Buffer counts;', xw, 'X chars as X counts them')
    assert n <= 2200 and xw <= 280 and len(SPEC['slides']) <= 10
