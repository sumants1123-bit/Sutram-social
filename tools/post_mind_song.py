#!/usr/bin/env python3
"""Self-inquiry: "A song gets stuck in your head. Where is it playing?" (made Tue 1 Dec 2026, for Wed 2 Dec 6:30 PM Toronto).

Sumant, Tue 1 Dec 2026 5:53 PM Toronto: "make a post in a inquiry discussion question way wherein have you ever wondered how a
[song] can get stuck in your mind completely with the music, with the tone, with the voice, with the rhythm ... the same mind
gives us a thought, I am doing this, I want to do that, I don't want to do this. Did we ever realize what is this mind ... that
can hold the music, the rhythm, the tone, the pitch, everything, somebody else's voice or your voice ... mind could store the
impression as it is and rewind it and replay it. It's like a storage memory. It's nothing different than the music storage. You
can play a cassette player ... Did we ever wonder where this thought comes from? And we think these are our thoughts ... make a
neat, clear post, not too long but not too short, but deliver the message. If you can add some little bit of visuals explaining
the concept, do that. The concept has to land, and then post on Insta."

Sources opened on 1 Dec: Patanjali, Yoga Sutras 1.6 ("These activities are: Sound intellection, unsound intellection, predication,
sleep, memory.") and 1.11 ("Memory is holding to mind-images of things perceived, without modifying them."), in Charles Johnston's
translation, The Yoga Sutras of Patanjali: The Book of the Spiritual Man (New York, 1912; Project Gutenberg eBook 2526, the year
from sacred-texts.com/hin/ysp/ysp00.htm). Public domain, quoted word for word. "Over 1,500 years ago" is safe for any of the
dates scholars give the Yoga Sutras. Everything else is Sumant's question, put in plain words. Stills only (tools/look_mind.py).

    python3 tools/post_mind_song.py && python3 tools/render_look.py specs/inquiry-song-in-your-head.json
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'inquiry-song-in-your-head'
YS = 'Patanjali, Yoga Sutras 1.11 · translated by Charles Johnston, 1912'

SLIDES = [
    {'type': 'cover', 'art': {'kind': 'mind', 'name': 'groove', 'size': 860},
     'title': 'A song gets stuck\nin your head.\nWhere is it playing?', 'titlesize': 86,
     'subtitle': 'A small question about the mind', 'subsize': 42},
    {'type': 'grid', 'cols': 2, 'cellsize': 46, 'celllab': 21, 'cellpad': 24, 'label': 'Think about it', 'title': 'It comes back whole', 'titlesize': 84,
     'cells': [['The tune', 'every note', ''], ['The words', 'every line', ''], ['The voice', 'even someone else’s', ''], ['The beat', 'and the pitch', '']],
     'body': ['Hours later it plays again, exactly as you heard it. You never pressed record.'], 'bodysize': 38},
    {'type': 'text', 'art': {'kind': 'mind', 'name': 'steps', 'size': 860}, 'label': 'Like a recorder', 'title': 'Hear. Keep. Replay.', 'titlesize': 84,
     'body': ['A cassette player does this. So does your phone.', 'The mind did it long before either was invented: it takes in an impression, keeps it as it is, and plays it back.'],
     'bodysize': 38},
    {'type': 'quote', 'label': 'Patanjali saw it too', 'quote': 'Memory is holding to mind-images of things perceived, without modifying them.',
     'source': YS, 'quotesize': 76, 'body': ['Over 1,500 years ago, he counted memory as one of the five activities of the mind (1.6).']},
    {'type': 'text', 'label': 'Nobody pressed play', 'title': 'It plays on its own', 'titlesize': 88,
     'body': ['It starts by itself: while you cook, drive, or try to sleep.', 'A smell, a word, a face, and an old moment plays again.', 'You did not choose it. It arrived.'],
     'bodysize': 40},
    {'type': 'stack', 'label': 'The same mind', 'title': 'Thoughts arrive\nthe same way', 'titlesize': 84, 'linesize': 44,
     'items': [['A wish', '“I want this.”'], ['A dislike', '“I don’t like that.”'], ['A claim', '“I am doing this.”']],
     'closing': 'They come up the way the song did. And we call them mine.', 'closingsize': 40},
    {'type': 'text', 'label': 'The question', 'title': 'So what\nis the mind?', 'titlesize': 104,
     'body': ['We think with it, choose with it, like and dislike with it, every moment of the day.', 'Do we know what it is? Or where a thought comes from?'],
     'bodysize': 40},
    {'type': 'rows', 'label': 'Try this', 'title': 'Watch the song', 'titlesize': 84,
     'items': [['1', 'When a song plays in your head, let it play'], ['2', 'Listen closely: the voice, the beat, the words'], ['3', 'Then ask: who is listening?']],
     'closing': 'What song is playing in your head right now? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SPEC = {'id': PID, 'look': 'day', 'kicker': 'Self-inquiry · The mind', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES}

CAPTION = """A song gets stuck in your head. Where is it playing?

The tune, the words, the singer's voice, the pitch, the beat. Hours later it plays again, exactly as you heard it. Even someone else's voice comes back as it was. You never pressed record.

A cassette player does this. So does your phone. The mind did it long before either was invented. It takes in an impression, keeps it as it is, and plays it back.

Patanjali saw this too. In the Yoga Sutras he counts memory as one of the five activities of the mind (1.6), and says: "Memory is holding to mind-images of things perceived, without modifying them." (1.11, translated by Charles Johnston, 1912)

And it plays on its own. While you cook, drive or try to sleep, a smell, a word or a face sets off an old moment again. Nobody pressed play.

The same mind gives us our thoughts. I want this. I don't like that. I am doing this. They come up the way the song did, and we call them mine.

We think with this mind, choose with it, like and dislike with it, every moment. Do we know what it is? Or where a thought comes from?

Try this. When a song plays in your head, let it play. Listen closely: the voice, the beat, the words. Then ask: who is listening?

What song is playing in your head right now? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#selfinquiry #mind #yogasutras #awareness #sutram"""

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    print(PID, 'spec and caption written')
