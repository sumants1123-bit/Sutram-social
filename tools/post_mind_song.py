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
dates scholars give the Yoga Sutras. Everything else is Sumant's question, put in plain words.

Sumant, Tue 1 Dec 2026 6:00 PM, after seeing the eight stills: "love every bit of it. Tell me if there's any visual as well. The
animated visual, that's my signature. ... towards the end ... add like a bunch of quotes about the minds, like how you added by
Patanjali Yoga Sutras and other ancient scripture books and big authors like Krishnamurti ... Add like 4 or 5 quotes ... And in the
end, you can also mention that as per Samkhya layers, there's a universal intelligence, there is universal consciousness, and
there's ego and I, ahamkara, which says I. And you are just a witness, observer of all." So: three moving slides (1, 3, 13; their
drawings and motion in tools/look_mind.py), five more voices (8 to 12), and Samkhya at the end (13, 14).
Quotes word for word, from plan/wisdom_bank.json (each opened 30 Nov 2026): Bhagavad Gita 6.35 (Swami Swarupananda, 1909),
Dhammapada 35 (F. Max Muller, 1881), Katha Upanishad 1.3.3 and 1.3.4 (Swami Paramananda, 1919). Krishnamurti and Ramana are under
copyright, so their teaching is put in our own words and says so: Krishnamurti, that thought makes the thinker (The First and Last
Freedom, 1954: "the relationship between thinker and thought"; Saanen, 31 July 1975, "Thought and the centre", jkrishnamurti.org,
opened 1 Dec); Ramana, ask to whom the thought came (Who Am I?, the bank's ramana-who). Samkhya Karika verse meanings checked on
1 Dec in Raghavan Iyer's translation (theosophytrust.org/922): 18 many selves, 19 the seer is witness and non-agent, 22 the order
of the layers, 23 intellect ascertains, 24 the I is self-assertion, 27 the mind, 33 the inner instrument works in all three times,
the senses only in the present, 35 the senses are the gates, 36 the instruments present all to the intellect for the seer.
Because classical Samkhya counts one seer per being (18), the slides say "pure consciousness" for the seer, and Sumant is told.

    python3 tools/post_mind_song.py && python3 tools/render_look.py specs/inquiry-song-in-your-head.json --motion
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'inquiry-song-in-your-head'
YS = 'Patanjali, Yoga Sutras 1.11 · translated by Charles Johnston, 1912'

SLIDES = [
    {'type': 'cover', 'art': {'kind': 'mind', 'name': 'groove', 'size': 860}, 'motion': 'mind', 'secs': 16,
     'title': 'A song gets stuck\nin your head.\nWhere is it playing?', 'titlesize': 86,
     'subtitle': 'A small question about the mind', 'subsize': 42},
    {'type': 'grid', 'cols': 2, 'cellsize': 46, 'celllab': 21, 'cellpad': 24, 'label': 'Think about it', 'title': 'It comes back whole', 'titlesize': 84,
     'cells': [['The tune', 'every note', ''], ['The words', 'every line', ''], ['The voice', 'even someone else’s', ''], ['The beat', 'and the pitch', '']],
     'body': ['Hours later it plays again, exactly as you heard it. You never pressed record.'], 'bodysize': 38},
    {'type': 'text', 'art': {'kind': 'mind', 'name': 'steps', 'size': 860}, 'motion': 'mind', 'secs': 16, 'label': 'Like a recorder', 'title': 'Hear. Keep. Replay.', 'titlesize': 84,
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
     'bodysize': 40, 'closing': 'Five teachers looked closely. Here is what they saw.', 'closingsize': 42},
    {'type': 'quote', 'label': 'Krishna, in the Gita', 'quotesize': 62,
     'quote': 'Without doubt, O mighty-armed, the mind is restless, and difficult to control; but through practice and renunciation, O son of Kunti, it may be governed.',
     'source': 'Bhagavad Gita 6.35 · translated by Swami Swarupananda, 1909',
     'body': ['Arjuna had just said the mind is as hard to hold as the wind (6.34).'], 'bodysize': 36},
    {'type': 'quote', 'label': 'The Buddha', 'quotesize': 64,
     'quote': 'It is good to tame the mind, which is difficult to hold in and flighty, rushing wherever it listeth; a tamed mind brings happiness.',
     'source': 'Dhammapada, verse 35 · translated by F. Max Müller, 1881',
     'body': ['“Listeth” is old English for “likes”: the mind runs wherever it likes.'], 'bodysize': 36},
    {'type': 'quote', 'teaching': True, 'label': 'J. Krishnamurti', 'quotesize': 74,
     'quote': 'Thought makes the thinker. Then the thinker says: these thoughts are mine.',
     'source': 'His teaching in our words · The First and Last Freedom, 1954',
     'body': ['The I in “I want this” is one more thought.'], 'bodysize': 38},
    {'type': 'quote', 'teaching': True, 'label': 'Ramana Maharshi', 'quotesize': 74,
     'quote': 'When a thought comes, ask:\nto whom did it come?\nTo me. Then ask: who am I?',
     'source': 'His teaching in our words · Who Am I?',
     'body': ['The same question as the song: who is listening?'], 'bodysize': 38},
    {'type': 'quote', 'label': 'The Katha Upanishad', 'quotesize': 54,
     'quote': 'Know the Atman (Self) as the lord of the chariot, and the body as the chariot. Know also the intellect to be the driver and mind the reins. The senses are called the horses; the sense objects are the roads…',
     'source': 'Katha Upanishad 1.3.3 and 1.3.4 · translated by Swami Paramananda, 1919',
     'body': ['Self, intellect, mind, senses: the same layers Samkhya maps.'], 'bodysize': 36},
    {'type': 'text', 'artpos': 'after', 'art': {'kind': 'mind', 'name': 'layers', 'size': 900}, 'motion': 'mind', 'secs': 16,
     'label': 'Samkhya, layer by layer', 'title': 'Where the song goes', 'titlesize': 74,
     'note': 'Samkhya Karika of Ishvarakrishna · verses 19, 22, 35, 36'},
    {'type': 'rows', 'label': 'And you?', 'title': 'You are the witness', 'titlesize': 84, 'keyw': 236,
     'items': [['Mahat', 'universal intelligence. It knows.'], ['Ahamkara', 'the I. It says “I” and “mine”.'],
               ['Manas', 'the mind. It keeps and replays.'], ['Purusha', 'the seer, pure consciousness.\nIt only watches.']],
     'closing': 'The song plays in the mind. The one watching it is you.', 'closingsize': 42,
     'note': 'Samkhya Karika of Ishvarakrishna · verses 19, 23, 24, 27, 33'},
    {'type': 'rows', 'label': 'Try this', 'title': 'Watch the song', 'titlesize': 84,
     'items': [['1', 'When a song plays in your head, let it play'], ['2', 'Listen closely: the voice, the beat, the words'], ['3', 'Then ask: who is listening?']],
     'closing': 'What song is playing in your head right now? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SPEC = {'id': PID, 'look': 'day', 'kicker': 'Self-inquiry · The mind', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES}

CAPTION = """A song gets stuck in your head. Where is it playing?

The tune, the words, the singer's voice, the beat. Hours later it plays again, exactly as you heard it. You never pressed record.

A cassette player does this. So does your phone. The mind did it first: it takes in an impression, keeps it as it is, and plays it back. Patanjali counts memory among the five activities of the mind (Yoga Sutras 1.6): "Memory is holding to mind-images of things perceived, without modifying them." (1.11, translated by Charles Johnston, 1912)

It plays on its own. And thoughts arrive the same way: I want this. I don't like that. I am doing this. We call them mine.

So what is the mind? Five teachers looked closely.
Krishna in the Gita (6.35): the mind is restless, and practice can govern it
The Buddha (Dhammapada 35): it runs wherever it likes, and a tamed mind brings happiness
Krishnamurti: thought makes the thinker, and the thinker calls the thoughts his
Ramana Maharshi: when a thought comes, ask to whom it came
The Katha Upanishad (1.3.3): the Self is the lord of the chariot, the mind is the reins

Samkhya maps us in layers: mahat, universal intelligence; ahamkara, the I that says "I" and "mine"; manas, the mind; the senses; the body. A song comes in through the senses, the mind keeps it, the I calls it mine, intelligence knows it. And purusha, the seer, pure consciousness, only watches (Samkhya Karika 19). You are that witness.

Try this. When a song plays in your head, let it play. Listen closely: the voice, the beat, the words. Then ask: who is listening?

What song is playing in your head right now? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#selfinquiry #mind #samkhya #yogasutras #sutram"""

if __name__ == '__main__':
    json.dump(SPEC, open(os.path.join(REPO, 'specs', f'{PID}.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, 'captions', f'{PID}.txt'), 'w').write(CAPTION)
    print(PID, 'spec and caption written')
