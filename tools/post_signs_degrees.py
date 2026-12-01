#!/usr/bin/env python3
"""Chart signs, how to read them: "Which graha starts it, which carries it, which shows it?" (made Tue 1 Dec 2026).

Sumant, Tue 1 Dec 2026 11:30 AM Toronto: "there's a Nadi concept like the lower degree becomes a source, middle degree
becomes a medium, and higher degree becomes a result, or visible tangible manifested results. So highlight those rules and
make some post on these two ... make some animations."

What the books in the Nadi bank say (checked rows, claude/nadi-thread/sutras.jsonl):
- NADI-C-002: two or three grahas in the same sign: their degrees must be considered before the combination is judged
  further (S06 = R. G. Rao, Fundamentals of Rao's System of Nadi Astrology, ch. 9, p. 19).
- NADI-C-008: grahas in signs of one direction are first taken together by direction, then put in order of degree and read as
  one combination (S06 ch. 12, p. 26); the row's note: the worked example reads the lowest degree first.
- NADI-T-029: grahas in one sign are analysed by their placement in degrees (S08 = J. Kumar, 100 Nadi Sutras Vol 2, sutra 54,
  p. 40). NADI-M-125: the grahas' exact signs and degrees are what matter for prediction (S06 p. 15).
- NADI-M-575 and NADI-M-606 (S08 sutra 37, p. 32): the Sun and Saturn in one sign, the Sun behind Saturn by degree: the native
  may work with the government; the Sun ahead of Saturn: the son joins the father's profession or works under his guidance.
  The Sun stands for government (NADI-M-115) and the father (NADI-M-036), Saturn for work (NADI-M-014), Rao's table, p. 15.
- The made-up example: Saturn, Mercury and Rahu in one sign, the combination of NADI-M-1104 (software, S06 p. 60).
The three names source, medium and result are not written in these books: they are Sutram's reading of the order the books
use (Sumant's teaching), and every slide that uses them says so. Ask Sumant for a book and page when this post is shown to him (not asked on 1 Dec).
The degrees in both examples are made up and labelled so; no person's chart and no engine values.

    python3 tools/post_signs_degrees.py          # writes specs/, captions/, x-drafts/
    python3 tools/render_look.py specs/signs-degree-order.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'signs-degree-order'
RAO = "R. G. Rao, Fundamentals of Rao's System of Nadi Astrology"
THREE = [{'graha': 'Mercury', 'deg': 4, 'role': 'source', 'word': 'knowledge'}, {'graha': 'Saturn', 'deg': 15, 'role': 'medium', 'word': 'work'},
         {'graha': 'Rahu', 'deg': 26, 'role': 'result', 'word': 'bigness'}]

SLIDES = [
    {'type': 'cover', 'art': {'kind': 'degbar', 'size': 900, 'mode': 'flow', 'label': 'One sign · 30 degrees',
                              'grahas': [{k: v for k, v in g.items() if k != 'word'} for g in THREE]},
     'title': 'Which graha starts it,\nwhich carries it,\nwhich shows it?', 'titlesize': 84,
     'subtitle': 'When grahas share a sign, read them by degree', 'subsize': 44},
    {'type': 'stack', 'label': 'What the books say', 'title': 'Read them in order', 'titlesize': 84, 'linesize': 35,
     'items': [['R. G. Rao, p. 19', 'When two or three grahas share a sign, their degrees must be considered before the combination is judged.'],
               ['R. G. Rao, p. 26', 'Grahas of one direction are taken together, put in order of degree and read as one combination. His example starts from the lowest degree.'],
               ['J. Kumar, sutra 54', 'Grahas in one sign are analysed by their placement in degrees.']],
     'body': ['Each sign is 30 degrees wide. A graha moving forward climbs from 0 to 30, then enters the next sign.'], 'bodysize': 33,
     'note': f'{RAO}, ch. 9 and 12 · J. Kumar, 100 Nadi Sutras Vol 2, p. 40'},
    {'type': 'text', 'art': {'kind': 'degbar', 'size': 900, 'mode': 'flow', 'label': 'Sutram’s reading', 'grahas': THREE}, 'motion': 'flow',
     'label': 'From low to high', 'title': 'Source, medium, result', 'titlesize': 78,
     'body': ['The lowest degree is the source, where the matter starts.', 'The middle one is the medium that carries it.',
              'The highest is the result: what you can see and touch.'], 'bodysize': 36,
     'note': 'The three names are Sutram’s reading of the order the books use'},
    {'type': 'text', 'art': {'kind': 'column', 'gap': 18, 'items': [
        {'kind': 'degbar', 'size': 820, 'mode': 'flow', 'label': 'The Sun behind Saturn',
         'grahas': [{'graha': 'Sun', 'deg': 6, 'role': 'source', 'word': 'government'}, {'graha': 'Saturn', 'deg': 21, 'role': 'result', 'word': 'work'}],
         'cap': 'The native may work with the government', 'capsize': 34},
        {'kind': 'degbar', 'size': 820, 'mode': 'flow', 'label': 'The Sun ahead of Saturn',
         'grahas': [{'graha': 'Saturn', 'deg': 6, 'role': 'source', 'word': 'work'}, {'graha': 'Sun', 'deg': 21, 'role': 'result', 'word': 'the father'}],
         'cap': 'The son joins the father’s profession, or works under him', 'capsize': 34}]},
     'motion': 'flow', 'label': 'The book’s example · degrees made up', 'title': 'Same two grahas, two stories', 'titlesize': 66,
     'note': 'J. Kumar, 100 Nadi Sutras Vol 2, sutra 37, p. 32 · the Sun: government and the father; Saturn: work (Rao’s table, p. 15)'},
    {'type': 'text', 'art': {'kind': 'degbar', 'size': 900, 'mode': 'flow', 'label': 'Example sign · degrees made up', 'grahas': THREE}, 'motion': 'flow',
     'label': 'Saturn + Mercury + Rahu in one sign', 'title': 'Read the chain', 'titlesize': 78,
     'body': ['Together they point to software (Rao, p. 60).', 'In this order, Sutram reads it as: knowledge, carried by steady work, shows up big. Software that reaches many people.'],
     'bodysize': 35, 'note': f'{RAO}, ch. 19, p. 60 · knowledge, work and bigness: his table, p. 15 · the reading of the order is Sutram’s'},
    {'type': 'stack', 'label': 'What it does not mean', 'title': 'Read it wisely', 'titlesize': 84, 'linesize': 36,
     'items': [['The combination comes first', 'What the grahas make together comes from all of them. The order tells how it unfolds.'],
               ['Whose words', 'Reading by degree is Rao’s and Kumar’s. Source, medium and result are Sutram’s names for the order.'],
               ['One thread', 'Timing and the rest of the chart shape what happens.']],
     'note': f'{RAO}, p. 19 and p. 26'},
    {'type': 'rows', 'label': 'Your turn', 'title': 'Check your own chart', 'titlesize': 80,
     'items': [['1', 'Find a sign with two or three grahas: ask your chart at asksutram.com'],
               ['2', 'Write down each graha’s degree in that sign'],
               ['3', 'Put them in order, lowest first: source, medium, result'],
               ['4', 'Read the chain: what starts, what carries, what shows']],
     'closing': 'What does your chain say? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SPEC = {'id': PID, 'look': 'day', 'kicker': 'Chart signs · Order by degree', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES}

CAPTION = """Which graha starts it, which carries it, which shows it?

When two or three grahas sit in one sign, Nadi astrology reads them by degree. Each sign is 30 degrees wide, and a graha moving forward climbs from 0 to 30.

What the books say. R. G. Rao: when two or three grahas share a sign, their degrees must be considered before the combination is judged (Fundamentals of Rao's System of Nadi Astrology, p. 19). He takes grahas of one direction together, puts them in order of degree and reads them as one combination, starting from the lowest (p. 26). J. Kumar: grahas in one sign are analysed by their placement in degrees (100 Nadi Sutras Vol 2, sutra 54, p. 40).

Sutram's reading of that order. The lowest degree is the source, where the matter starts. The middle one is the medium that carries it. The highest is the result, what you can see.

The book's own example (J. Kumar, sutra 37, p. 32). The Sun and Saturn in one sign. The Sun behind Saturn by degree: the native may work with the government. The Sun ahead of Saturn: the son joins the father's profession, or works under his guidance. In Rao's table the Sun is government and the father, Saturn is work. Same two grahas, two stories.

A made-up example. Mercury at 4 degrees, Saturn at 15, Rahu at 26. Together they point to software (Rao, p. 60). Read in order: knowledge, carried by steady work, shows up big.

What it does not mean. What the grahas make comes from all of them together; the order tells how it unfolds. Timing and the rest of the chart shape what happens.

What does your chain say? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#nadiastrology #bhrigunandinadi #jyotish #vedicastrology #sutram"""

X = """Which graha starts it, which carries it, which shows it? Nadi reads grahas in one sign by degree (R. G. Rao, p. 19). Sun behind Saturn: may work with the government. Sun ahead: the father's profession (J. Kumar, sutra 37).

asksutram.com
sutram.ca/newsletter"""

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    open(os.path.join(REPO, 'x-drafts', f'{PID}-x.txt'), 'w').write(X)
    print(PID, 'spec, caption and X text written')
