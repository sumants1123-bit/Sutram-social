#!/usr/bin/env python3
"""Nadi lesson 22, rebuilt in depth: "Which graha answers your question?" (Monday 30 Nov 2026, 12 PM Toronto).

Rule 12 of the Nadi rules series (start with its graha). The thin version (specs/lesson22-its-graha.json) was paused on
23 Nov and stays in Buffer drafts; this is its rebuild under rules_23nov, on the pattern of tools/post_rahu_ketu.py.
One question on the cover; the rule and its Sanskrit word; why a Nadi reading starts at a graha and a house reading at the
rising sign; Rao's table by question and by person; a worked example on Monday's sky read as a chart (two moving slides);
what was found; what it does not mean; your turn. Grid X post 5, so the night look.

Engine (tools/sky.py: Swiss Ephemeris, Lahiri, mean node, Toronto time), run 28 Nov 2026, for Mon 30 Nov 2026 12:00 PM:
- Sun Scorpio 14.26, Moon Leo 7.36, Mars Leo 7.59, Mercury Libra 27.39, Jupiter Leo 2.54, Venus Libra 3.60,
  Saturn Pisces 13.79 (retrograde), Rahu Aquarius 0.27, Ketu Leo 0.27.
- Rahu and Ketu are within 1.5 degrees of a sign edge (they change signs Sat 5 Dec 12:03 PM), so the wheel puts them on the
  line between the two signs. Every other graha is more than 2.5 degrees inside its sign. The discs stand in slots inside
  their sign: the wheel shows the sign, not the degree.
- The example question (study) starts at Mercury in Libra: Venus is in the same sign; the Sun is one sign ahead (Scorpio);
  Virgo (one sign behind) and Aries (across) are empty at noon. Mercury leaves Libra Wed 2 Dec 6:58 AM, so the slides say
  "Monday's sky".
- How long a sign lasts: the rising sign about 2 hours (12 signs rise in a day); the Moon 27.3 days / 12 = about 2.3 days;
  Saturn 29.5 years / 12 = about 2.5 years. Plain astronomy.

Sources. The Nadi rule bank (claude/nadi-thread/sutras.jsonl in the Jyotish Business project) holds each rule as checked,
with the place it was read; the books were opened 13, 14 and 24 Nov 2026 (sources.json):
- R. G. Rao, Bhrigu Nandi Nadi, author's introduction as printed by the bookseller (S05; exoticindia.com):
  para 8: to study one matter, first find the graha that signifies it, then consider the houses next to it and the 7th
  from it (NADI-M-144, NADI-T-013); para 2: the rising sign is not the main factor (NADI-M-146); para 4: Jupiter for the
  birth of children, Venus for marriage, Saturn for profession (NADI-M-140, M-139, M-014); para 5: weigh a graha in the
  same sign, in the sign behind, in the 7th, and the lord of its sign (NADI-T-008, T-009, T-010, T-012). His Fundamentals
  (S06), ch. 7, p. 13, adds that the 2nd, 5th, 7th, 9th and 11th signs from each graha are to be considered (NADI-T-007),
  which is where "one sign ahead" comes from.
- R. G. Rao, Fundamentals of Rao's System of Nadi Astrology (S06), ch. 7, p. 15, the karakatwa table: Sun father (M-036),
  status (M-035), eminent persons (M-037); Moon mother (M-103), mind (M-629), changes (M-042); Mars second brother (M-016),
  husband in a female chart (M-056); Mercury education (M-076), business (M-072), knowledge (M-074), friends (M-534),
  third brother (M-071); Jupiter guru (M-088), guide (M-089), the self in a male chart (M-166); Venus wife (M-067),
  wealth (M-118), the house (M-062), luxury (M-708), the self in a female chart (M-167); Saturn profession (M-014),
  elder brother (M-009). Ch. 14, pp. 30 to 32: Venus is a friend of Mercury (M-234); Mercury is a friend of the Sun (M-221).
- Jitender Kumar, 100 Nadi Sutras, vol. 2 (S08), p. 33 (sutra 39; the number is inferred, its heading is not legible in the
  scan, so the slide gives the page): in Nadi the karakas carry the utmost weight (NADI-M-749).
- One web page on this method says the rising sign is discarded altogether (S01, astroindus.com; the bank records it as a
  differing reading under NADI-M-146). The slide says "some writers".
- karaka: "making, doing, acting; who or what does or produces or creates" (Wiktionary's Sanskrit entry, read through
  kaikki.org, opened 28 Nov 2026).
Held rows of the bank (illness, religion, conduct) are not used.
Sutram's own reading, labelled on the slides: "the house is the place, the graha is the one who acts"; the last line of the
worked example; the three cards of "Read it wisely" apart from Rao's line on the rising sign.

    python3 tools/post_which_graha.py        # writes specs/, captions/, x-drafts/
    python3 tools/render_look.py specs/lesson22-which-graha.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'lesson22-which-graha'
ORB = lambda k, r: dict(kind=k, r=r, rings=False) if k == 'sun' else dict(kind=k, r=r, illum=1.0) if k == 'moon' else dict(kind=k, r=r)
SKY = dict(Sun=224.26, Moon=127.36, Mars=127.59, Mercury=207.39, Jupiter=122.54, Venus=183.60, Saturn=343.79, Rahu=300.27, Ketu=120.27)
LEGEND = 'Su Sun · Mo Moon · Ma Mars · Me Mercury · Ju Jupiter · Ve Venus · Sa Saturn · Ra Rahu · Ke Ketu · dashed: between two signs'

SPEC = dict(id=PID, look='night', kicker='Nadi lesson 22 · Reading a chart', slides=[
    dict(type='cover', orbs=[ORB('saturn', 64), ORB('mercury', 56), ORB('venus', 66)], orbgap=34, motion='rise',
         title='Which graha answers\nyour question?', titlesize=98, subtitle='Where a Nadi reading begins', subsize=46),
    dict(type='text', label='The rule', title='Start with its graha', titlesize=92,
         body=['Nadi (NAA-dee) is an Indian school of chart reading. This series follows the books of R.\u00a0G.\u00a0Rao.',
               'Its first move: to read one part of your life, find the graha that stands for it.',
               'That graha is its karaka (KAA-ra-ka), Sanskrit for “the one who does”.'], bodysize=37,
         closing='Work has a graha. So does study. So does your mother.', closingsize=42,
         note='R. G. Rao, Bhrigu Nandi Nadi, author’s introduction'),
    dict(type='stack', label='Why start there', title='Two ways into a chart', titlesize=84, linesize=39,
         items=[['The house way', 'Start at the rising sign and count houses. Work is the 10th house.'],
                ['The Nadi way', 'Start at the graha. Work is Saturn, wherever Saturn sits.']],
         body=['Rao writes that the rising sign is not the main factor. A later Nadi book adds that the karakas carry the most weight.',
               'Sutram’s reading: the house is the place, the graha is the one who acts.'], bodysize=34,
         closing='A graha keeps its sign for days or years. The rising sign changes about every two hours.', closingsize=38,
         note='Rao, Bhrigu Nandi Nadi, introduction · J. Kumar, 100 Nadi Sutras, p. 33'),
    dict(type='grid', cols=2, cellsize=46, celltext=29, celllab=20, cellpad=14, label='Rao’s table · what you ask about', title='Find your question', titlesize=84,
         cellorbs=[ORB('saturn', 22), ORB('mercury', 24), ORB('venus', 25), ORB('jupiter', 27), ORB('venus', 25), ORB('moon', 24)],
         cells=[['Work', 'Saturn', 'profession'], ['Study, business', 'Mercury', 'education, knowledge'],
                ['Marriage', 'Venus', 'the wife · a husband is read from Mars'], ['Children', 'Jupiter', 'also your teacher and guide'],
                ['Money, home', 'Venus', 'wealth, the house, luxury'], ['Your mind', 'The Moon', 'the mind, changes']],
         note='R. G. Rao, Fundamentals, ch. 7 · Bhrigu Nandi Nadi, introduction'),
    dict(type='grid', cols=2, cellsize=44, celltext=28, celllab=20, cellpad=20, label='Rao’s table · who you ask about', title='Find the person', titlesize=84,
         cells=[['Father', 'The Sun', ''], ['Mother', 'The Moon', ''], ['Wife', 'Venus', ''], ['Husband', 'Mars', 'in a woman’s chart'],
                ['Teacher, guide', 'Jupiter', ''], ['Friends', 'Mercury', ''],
                ['Brothers', 'Saturn, Mars, Mercury', 'the elder, the second, the third'],
                ['You yourself', 'Jupiter or Venus', 'a man’s chart · a woman’s chart']],
         note='Rao, Fundamentals of Rao’s System of Nadi Astrology, ch. 7'),
    dict(type='text', art=dict(kind='sky', size=620, grahas=SKY, asks=[['Saturn', 'Work'], ['Mercury', 'Study'], ['Moon', 'Mother']], mode='asks'),
         motion='still', label='Watch it work · Monday’s sky as a chart', title='One chart, three questions', titlesize=74,
         closing='Each question starts at a different graha', closingsize=40, note=LEGEND),
    dict(type='text', art=dict(kind='sky', size=610, grahas=SKY, focus='Mercury', around=[[0, 'with it'], [1, 'one ahead'], [11, 'one behind'], [6, 'across']], mode='around'),
         motion='still', label='A question about study · Mercury', title='Then look around it', titlesize=74,
         closing='Venus sits with Mercury. The Sun is one sign ahead.', closingsize=40,
         note='What to weigh: Rao, Bhrigu Nandi Nadi, introduction'),
    dict(type='stack', label='What we found', title='Study, in this chart', titlesize=84, linesize=37,
         items=[['Its graha', 'Mercury, in Libra'],
                ['With it', 'Venus, lord of Libra and Mercury’s friend: wealth, luxury, the home'],
                ['One sign ahead', 'The Sun, also Mercury’s friend: status, people in high places'],
                ['Behind it and across', 'No one']],
         closing='Sutram’s reading: learning tied to money and comfort, with standing as the next step', closingsize=38,
         note='Friends: Rao, Fundamentals, ch. 14 · meanings: ch. 7'),
    dict(type='stack', label='What it does not mean', title='Read it wisely', titlesize=84, linesize=36,
         items=[['On the rising sign', 'Rao says it is not the main factor. Some writers go further and drop it. Teachers differ here.'],
                ['One graha, many meanings', 'Venus is wealth, the home and the wife at once. Your question picks which one you read.'],
                ['A start, not a verdict', 'The graha shows where to look. Its sign, its neighbours and the timing finish the reading.']],
         note='The second and third cards are Sutram’s reading'),
    dict(type='rows', label='Your turn', title='Check your own chart', titlesize=80,
         items=[['1', 'Name your question: work, study, a parent'],
                ['2', 'Pick its graha from Rao’s table'],
                ['3', 'Find that graha’s sign in your birth chart'],
                ['4', 'Note who sits with it, one sign behind, one ahead and across']],
         closing='Ask which graha carries your question at asksutram.com', closingsize=40, note='Weekly newsletter · sutram.ca/newsletter'),
])

CAPTION = """Which graha answers your question?

A chart has nine grahas: the Sun, the Moon, Mars, Mercury, Jupiter, Venus, Saturn, and the shadow points Rahu and Ketu. Nadi (NAA-dee), an Indian school of chart reading, starts every reading with one of them.

The rule, from R. G. Rao's introduction to Bhrigu Nandi Nadi: to study one part of your life, first find the graha that stands for it. That graha is its karaka (KAA-ra-ka), Sanskrit for "the one who does".

Why start there? The usual way starts at the rising sign and counts houses, so work is the 10th house. Rao writes that the rising sign is not the main factor, and Jitender Kumar's 100 Nadi Sutras adds that the karakas carry the most weight. Sutram's reading: the house is the place, the graha is the one who acts. A graha keeps its sign for days or years, the rising sign for about two hours, so this step does not need the exact minute of birth.

Rao's table (Fundamentals of Rao's System of Nadi Astrology, ch. 7; marriage and children from his introduction):
Work: Saturn
Study and business: Mercury
Marriage: Venus, the wife; a husband is read from Mars
Children, a teacher, a guide: Jupiter
Money, home, luxury: Venus
Father: the Sun. Mother and your mind: the Moon
Friends: Mercury
You yourself: Jupiter in a man's chart, Venus in a woman's

Watch it work on Monday's sky. A question about study starts at Mercury, in Libra. Rao lists what to weigh around a graha: who sits in its sign, in the signs next to it and across, and the lord of its sign. Venus sits with Mercury, is lord of Libra, and Rao counts her as Mercury's friend. The Sun is one sign ahead, also a friend. Sutram's reading: learning tied to money and comfort, with standing as the next step.

What it does not mean. Some writers drop the rising sign altogether; Rao only says it is not the main factor. And the graha starts a reading; it is never the whole verdict.

Which question would you ask your chart first? Tell us in the comments.

Next Monday: what a graha does when it stands still

Ask which graha carries your question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#nadiastrology #jyotish #vedicastrology #sutram
"""

X = """Which graha answers your question?

Nadi reading starts with the graha that stands for the matter, its karaka: Saturn for work, Mercury for study, Venus for marriage, Jupiter for children (R. G. Rao).

asksutram.com
sutram.ca/newsletter
"""
X_SLIDES = [1, 4, 7, 10]

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    open(os.path.join(REPO, 'x-drafts', f'{PID}-x.txt'), 'w').write(X)
    c = CAPTION.strip(); n = len(c) + c.count('\n')
    xw = len(X.strip()) - len('asksutram.com') - len('sutram.ca/newsletter') + 2 * 23
    print(PID, len(SPEC['slides']), 'slides;', len(c), 'caption chars,', n, 'as Buffer counts;', xw, 'X chars as X counts them')
    assert n <= 2200 and xw <= 280 and len(SPEC['slides']) <= 10
