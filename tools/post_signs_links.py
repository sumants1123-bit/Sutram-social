#!/usr/bin/env python3
"""Chart signs, how to read them: "Why do some grahas work together, and others face off?" (made Tue 1 Dec 2026).

Sumant, Tue 1 Dec 2026 11:30 AM Toronto: "other rules ... how 5, 9 support him, 2, 1[2] are whatever the function they
perform, and how 3, 11 are opposition, energetically, visually explain ... so that makes sense. That's why it's an
opposition ... make some animations ... so that it becomes a prediction hub." Read as: the 1st, 5th and 9th (same
direction), the 2nd and 12th (next door) and the 3rd, 7th and 11th (the direction across), the links every Chart signs post
uses. Every rule is a checked row of the Nadi bank (claude/nadi-thread/sutras.jsonl, Jyotish Business project):
- The four directions: NADI-T-001 (S06 = R. G. Rao, Fundamentals of Rao's System of Nadi Astrology, ch. 8, pp. 16 to 18: the
  direction table, East Aries Leo Sagittarius, South Taurus Virgo Capricorn, West Gemini Libra Aquarius, North Cancer Scorpio
  Pisces; grahas in signs of one direction are treated as conjoined, a directional aspect, p. 17), NADI-T-034 (p. 53).
- Same direction, 5th and 9th: NADI-T-021 (S02 = J. Kumar, Nadi Jyotisha Vol 1, p. 13: 75 percent, because they share the same
  elemental nature). Same sign: NADI-T-017 (S02 p. 19: 75 to 100 percent).
- The direction across, 7th and its trines the 3rd and 11th: NADI-T-023 (S02 p. 20: grahas of opposite direction, 50 percent;
  also S06 p. 18, the heading on why the 3rd and 7th aspects are taken). NADI-T-037 (S09, B. Sakurkar, Saptarishis: East with
  West, North with South, connected; the page says the link works both ways).
- Next door, 2nd and 12th: NADI-T-018 (S02 p. 15: 20 to 90 percent, by the direction of motion and the speed of the grahas),
  NADI-T-009 (S05: the 12th, the sign behind, is taken into account), NADI-T-032 (S08 = J. Kumar, 100 Nadi Sutras Vol 2,
  sutra 54, p. 40: grahas on either side affect a graha for good or for ill), NADI-T-003 (S06 p. 27: a retrograde graha
  aspects the sign behind it with half its strength), NADI-T-014 (S02 p. 19: strength depends on motion and speed).
- What Rao lists: NADI-T-007 (S06 p. 13: the 2nd, 5th, 7th, 9th and 11th are considered). The 4th, 6th, 8th and 10th are in no
  list of these books; slide 6 says only that.
Sutram's own reading, labelled: walking together, facing each other across a table, next door ahead and behind (the pictures
for the three kinds of link). The example chart (slide 7) is made up: Saturn Aries, Sun Leo, Moon Libra, Mercury Taurus,
Jupiter Cancer, each in the middle of its sign; no person's chart and no engine values.

    python3 tools/post_signs_links.py          # writes specs/, captions/, x-drafts/
    python3 tools/render_look.py specs/signs-how-grahas-link.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'signs-how-grahas-link'
RAO = "R. G. Rao, Fundamentals of Rao's System of Nadi Astrology"
EX = {'Saturn': 15.0, 'Sun': 135.0, 'Moon': 195.0, 'Mercury': 45.0, 'Jupiter': 105.0}
MARKS = [[0, 'Saturn', ['Saturn']], [4, '5th', ['Sun']], [6, '7th', ['Moon']], [1, '2nd', ['Mercury']]]

SLIDES = [
    {'type': 'cover', 'art': {'kind': 'dirwheel', 'mode': 'directions', 'size': 560, 'legend': True},
     'title': 'Why do some grahas\nwork together,\nand others face off?', 'titlesize': 84,
     'subtitle': 'The four directions behind every Nadi reading', 'subsize': 42},
    {'type': 'grid', 'cols': 2, 'cellsize': 44, 'celllab': 20, 'cellpad': 22, 'label': 'R. G. Rao’s table', 'title': 'Every sign\nhas a direction', 'titlesize': 84,
     'cells': [['East · fire', 'Aries, Leo, Sagittarius', ''], ['South · earth', 'Taurus, Virgo, Capricorn', ''],
               ['West · air', 'Gemini, Libra, Aquarius', ''], ['North · water', 'Cancer, Scorpio, Pisces', '']],
     'body': ['The three signs of one direction are 1st, 5th and 9th from one another, and share one element.'], 'bodysize': 36,
     'note': f'{RAO}, ch. 8, pp. 16 to 18 · J. Kumar, Nadi Jyotisha, ch. 2, pp. 12 to 13'},
    {'type': 'text', 'art': {'kind': 'dirwheel', 'mode': 'trine', 'focus': 0, 'graha': 'Saturn', 'size': 520, 'legend': False}, 'motion': 'trine',
     'label': '1st, 5th, 9th · same direction', 'title': 'They walk together', 'titlesize': 76,
     'closing': 'Leo and Sagittarius are 5th and 9th from Aries: East, all three fire. Rao counts grahas here as joined. Kumar gives them 75 percent, and one sign 75 to 100.',
     'closingsize': 34, 'note': f'{RAO}, p. 17 · J. Kumar, Nadi Jyotisha, pp. 13 and 19 · the picture of walking together is Sutram’s'},
    {'type': 'text', 'art': {'kind': 'dirwheel', 'mode': 'face', 'focus': 0, 'graha': 'Saturn', 'size': 520, 'legend': False}, 'motion': 'face',
     'label': '3rd, 7th, 11th · the direction across', 'title': 'They face each other', 'titlesize': 76,
     'closing': 'Libra is 7th from Aries. Gemini and Aquarius, 3rd and 11th, share Libra’s direction, West, across from East. So all three face Saturn: 50 percent, both ways.',
     'closingsize': 34, 'note': f'J. Kumar, Nadi Jyotisha, p. 20 · {RAO}, p. 18 · B. Sakurkar, Saptarishis Astrology · the picture of facing is Sutram’s'},
    {'type': 'text', 'art': {'kind': 'dirwheel', 'mode': 'next', 'focus': 0, 'graha': 'Saturn', 'size': 520, 'legend': False}, 'motion': 'next',
     'label': '2nd, 12th · next door', 'title': 'One ahead, one behind', 'titlesize': 76,
     'closing': 'Taurus is ahead: the sign Saturn walks into next. Pisces is behind: the sign it has left. Kumar gives neighbours 20 to 90 percent, by speed and which way they move.',
     'closingsize': 34, 'note': 'J. Kumar, Nadi Jyotisha, p. 15; 100 Nadi Sutras Vol 2, sutra 54, p. 40 · the ahead and behind picture is Sutram’s'},
    {'type': 'rows', 'label': 'The order of strength', 'title': 'Who counts, and how much', 'titlesize': 78, 'keyw': 300,
     'items': [['Same sign', '75 to 100 percent'], ['5th, 9th', '75 percent: the same direction'], ['7th, 3rd, 11th', '50 percent: the direction across'],
               ['2nd, 12th', '20 to 90 percent: by motion and speed'], ['4th, 6th, 8th, 10th', 'in none of these lists']],
     'note': f'J. Kumar, Nadi Jyotisha, pp. 13, 15, 19, 20 · {RAO}, p. 13 lists the 2nd, 5th, 7th, 9th and 11th'},
    {'type': 'text', 'art': {'kind': 'pair', 'gap': 30, 'items': [
        {'kind': 'sky', 'size': 410, 'grahas': EX, 'mode': 'asks', 'cap': 'Western wheel', 'marks': MARKS},
        {'kind': 'diamond', 'size': 400, 'grahas': EX, 'first': 0, 'mode': 'asks', 'cap': 'North Indian chart', 'marks': MARKS}]},
     'motion': 'still', 'label': 'Example chart · made up', 'title': 'Read it from Saturn', 'titlesize': 74,
     'closing': 'The Sun in Leo walks with Saturn. The Moon in Libra faces it. Mercury in Taurus is next door. Jupiter in Cancer, 4th, is not linked.',
     'closingsize': 35, 'note': 'Sa Saturn · Su Sun · Mo Moon · Me Mercury · Ju Jupiter · Aries (1) at the top'},
    {'type': 'stack', 'label': 'What it does not mean', 'title': 'Read it wisely', 'titlesize': 84, 'linesize': 36,
     'items': [['Facing is a link', 'Grahas across act on each other at half strength, both ways: they can push, trade or balance.'],
               ['Motion changes it', 'A graha moving backward also looks at the sign behind it, and speed changes the share next door.'],
               ['Whose words', 'Directions and strengths are Rao’s and Kumar’s. Walking, facing and next door are Sutram’s pictures.']],
     'note': f'{RAO}, p. 27 · J. Kumar, Nadi Jyotisha, p. 19'},
    {'type': 'rows', 'label': 'Your turn', 'title': 'Check your own chart', 'titlesize': 80,
     'items': [['1', 'Pick a graha and find its sign: ask your chart at asksutram.com'],
               ['2', 'The other two signs of its direction (5th, 9th): who sits there walks with it'],
               ['3', 'The signs across (3rd, 7th, 11th): who sits there faces it'],
               ['4', 'Then next door, the 2nd and the 12th']],
     'closing': 'Which graha faces your Saturn? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SPEC = {'id': PID, 'look': 'day', 'kicker': 'Chart signs · How grahas link', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES}

CAPTION = """Why do some grahas work together, and others face off?

Every Chart signs post says two grahas are joined. Here is what that means in Nadi astrology, and why.

R. G. Rao gives each sign a direction (Fundamentals of Rao's System of Nadi Astrology, ch. 8). East: Aries, Leo, Sagittarius, the fire signs. South: Taurus, Virgo, Capricorn, earth. West: Gemini, Libra, Aquarius, air. North: Cancer, Scorpio, Pisces, water. The three signs of one direction are 1st, 5th and 9th from one another.

1. Same direction, the 5th and 9th: they walk together. Rao counts grahas in one direction as joined (p. 17). J. Kumar gives them 75 percent, because they share one element, and one sign 75 to 100 (Nadi Jyotisha, pp. 13 and 19)
2. The direction across, the 7th: Libra faces Aries. The 3rd and 11th, Gemini and Aquarius, share Libra's direction, West, so they face Aries too. That is why the 3rd and 11th count with the 7th. Kumar gives them 50 percent (p. 20), and the link works both ways
3. Next door, the 2nd and 12th: the sign a graha walks into next, and the one it has left. Kumar gives them 20 to 90 percent, by speed and which way they move (p. 15)
4. The 4th, 6th, 8th and 10th are in none of these lists

Watch it in a made-up chart: Saturn in Aries. The Sun in Leo walks with it, the Moon in Libra faces it, Mercury in Taurus is next door, Jupiter in Cancer is not linked. Shown on the wheel and on the North Indian chart.

What it does not mean. Facing is a link at half strength: grahas across can push, trade or balance. Motion changes things: a graha moving backward also looks at the sign behind it (Rao, p. 27). The pictures of walking, facing and next door are Sutram's; the rules are Rao's and Kumar's.

Which graha faces your Saturn? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#nadiastrology #bhrigunandinadi #jyotish #vedicastrology #sutram"""

X = """Why do some grahas work together, and others face off? In Nadi, the 5th and 9th share a direction (75%), the 3rd, 7th and 11th face it (50%), the 2nd and 12th are next door (J. Kumar, Nadi Jyotisha).

asksutram.com
sutram.ca/newsletter"""

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    open(os.path.join(REPO, 'x-drafts', f'{PID}-x.txt'), 'w').write(X)
    print(PID, 'spec, caption and X text written')
