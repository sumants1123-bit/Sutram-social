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
Sumant, 6:42 PM: every quote at the end, the inquiry first; the Gita 6.35 slide deleted, the chariot kept. 14 slides; moving 1, 3, 12
(the layers slide keeps seed 13 * 13 + 25, the border it was filmed with, so its clip needs no new render).

    python3 tools/post_mind_song.py && python3 tools/render_look.py specs/inquiry-song-in-your-head.json --motion --only 1
    python3 tools/render_look.py specs/inquiry-what-is-the-mind.json --motion --only 1   (slide 7's clip is the layers clip, as it is)
"""
import json, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PID = 'inquiry-song-in-your-head'
YS = 'Patanjali, Yoga Sutras 1.11 · translated by Charles Johnston, 1912'

PID2, PID3 = 'inquiry-how-the-mind-works', 'inquiry-who-is-listening'

# Sumant, 1 Dec 7:11 PM: "for part 2, give me more quotes options"; then, on the options: "I want [quotes] which explains the functioning
# and the nature of mind, not that, oh, it's good to control mind ... Like how Krishnamurti is explaining the functioning of mind, or how
# Krishna is explaining psychological structure and functioning of mind." He picked fourteen and chose three parts over one long Part 2.
# Checked word for word on 1 Dec: Gita 2.14 (bank), 2.62-63, 3.27, 3.42 (Swarupananda 1909, gitatalks.ocoy.org PDF); Yoga Sutras 1.2,
# 2.6, 2.7, 2.8 and Vivekananda's lake on 1.2 (Raja Yoga 1896, vivekananda.net); Kena 1.2 and 1.5, Katha 1.3.10 (Paramananda 1919,
# Gutenberg 3283). In our words: Krishnamurti, the observer is the observed (Freedom from the Known, kfoundation.org excerpt); Ramana,
# apart from thoughts there is no mind, and the I thought is the first (Who Am I?, questions 8 and 9, archive.arunachala.org).
SLIDES1 = [
    {'type': 'cover', 'art': {'kind': 'mind', 'name': 'groove', 'size': 860}, 'motion': 'mind', 'secs': 16,
     'title': 'A song gets stuck\nin your head.\nWhere is it playing?', 'titlesize': 86,
     'subtitle': 'A small question about the mind · Part 1 of 3', 'subsize': 40},
    {'type': 'grid', 'cols': 2, 'cellsize': 46, 'celllab': 21, 'cellpad': 24, 'label': 'Think about it', 'title': 'It comes back whole', 'titlesize': 84,
     'cells': [['The tune', 'every note', ''], ['The words', 'every line', ''], ['The voice', 'even someone else’s', ''], ['The beat', 'and the pitch', '']],
     'body': ['Hours later it plays again, exactly as you heard it. You never pressed record.'], 'bodysize': 38},
    {'type': 'text', 'art': {'kind': 'mind', 'name': 'steps', 'size': 860}, 'motion': 'mind', 'secs': 16, 'label': 'Like a recorder', 'title': 'Hear. Keep. Replay.', 'titlesize': 84,
     'body': ['A cassette player does this. So does your phone.', 'The mind did it long before either was invented: it takes in an impression, keeps it as it is, and plays it back.'],
     'bodysize': 38},
    {'type': 'text', 'label': 'Nobody pressed play', 'title': 'It plays on its own', 'titlesize': 88,
     'body': ['It starts by itself: while you cook, drive, or try to sleep.', 'A smell, a word, a face, and an old moment plays again.', 'You did not choose it. It arrived.'],
     'bodysize': 40},
    {'type': 'stack', 'label': 'The same mind', 'title': 'Thoughts arrive\nthe same way', 'titlesize': 84, 'linesize': 44,
     'items': [['A wish', '“I want this.”'], ['A dislike', '“I don’t like that.”'], ['A claim', '“I am doing this.”']],
     'closing': 'They come up the way the song did. And we call them mine.', 'closingsize': 40},
    # Sumant, 7:11 PM: "in part [1], add krishnamurti thinker as well"
    {'type': 'quote', 'teaching': True, 'label': 'J. Krishnamurti', 'quotesize': 74,
     'quote': 'Thought makes the thinker. Then the thinker says: these thoughts are mine.',
     'source': 'His teaching in our words · The First and Last Freedom, 1954',
     'body': ['The I in “I want this” is one more thought.'], 'bodysize': 38},
    {'type': 'text', 'label': 'The question', 'title': 'So what\nis the mind?', 'titlesize': 104,
     'body': ['We think with it, choose with it, like and dislike with it, every moment of the day.', 'Do we know what it is? Or where a thought comes from?'],
     'bodysize': 40, 'closing': 'Part 2: how the mind works, in the teachers’ words.', 'closingsize': 42},
    {'type': 'rows', 'label': 'Try this', 'title': 'Watch the song', 'titlesize': 84,
     'items': [['1', 'When a song plays in your head, let it play'], ['2', 'Listen closely: the voice, the beat, the words'], ['3', 'Then ask: who is listening?']],
     'closing': 'What song is playing in your head right now? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SLIDES2 = [
    # the Samkhya layers drawing, moving, as the cover: a song passing through the layers of the mind is how the mind works
    {'type': 'cover', 'art': {'kind': 'mind', 'name': 'layers', 'size': 720}, 'motion': 'mind', 'secs': 16,
     'title': 'How does\nthe mind work?', 'titlesize': 84, 'subtitle': 'The teachers answer · Part 2 of 3', 'subsize': 38},
    {'type': 'stack', 'label': 'Patanjali, Yoga Sutras', 'title': 'What the mind does', 'titlesize': 72, 'linesize': 36, 'cardgap': 24,
     'items': [['1.2', '“Yoga is restraining the mind-stuff (Chitta) from taking various forms (Vrittis).”'],
               ['1.11', '“Memory is holding to mind-images of things perceived, without modifying them.”'],
               ['2.6', '“Egoism is the identification of the seer with the instrument of seeing.”'],
               ['2.7 and 2.8', '“Attachment is that which dwells on pleasure.” “Aversion is that which dwells on pain.”']],
     'note': '1.2, 2.6, 2.7, 2.8 tr. Swami Vivekananda, 1896 · 1.11 tr. Charles Johnston, 1912'},
    {'type': 'quote', 'label': 'Swami Vivekananda', 'quotesize': 46,
     'quote': 'The bottom of a lake we cannot see, because its surface is covered with ripples. It is only possible for us to catch a glimpse of the bottom, when the ripples have subsided, and the water is calm. … The bottom of the lake is our own true Self; the lake is the Chitta and the waves the Vrittis.',
     'source': 'Raja Yoga, 1896 · on Yoga Sutra 1.2', 'body': ['Chitta: the mind-stuff. Vrittis: its waves, the thoughts.'], 'bodysize': 34},
    {'type': 'stack', 'label': 'Krishna, in the Gita', 'title': 'The senses, and the doer', 'titlesize': 72, 'linesize': 37, 'cardgap': 24,
     'items': [['2.14', '“Notions of heat and cold, of pain and pleasure, are born, O son of Kunti, only of the contact of the senses with their objects. They have a beginning and an end. They are impermanent in their nature.”'],
               ['3.27', '“The gunas of Prakriti perform all action. With the understanding deluded by egoism, man thinks, ‘I am the doer.’”']],
     'body': ['Prakriti: nature. Gunas: its three qualities, clarity, activity and heaviness.'], 'bodysize': 32,
     'note': 'Bhagavad Gita · translated by Swami Swarupananda, 1909'},
    {'type': 'quote', 'label': 'Krishna, in the Gita', 'quotesize': 50,
     'quote': 'Thinking of objects, attachment to them is formed in a man. From attachment longing, and from longing anger grows. From anger comes delusion, and from delusion loss of memory. From loss of memory comes the ruin of discrimination, and from the ruin of discrimination he perishes.',
     'source': 'Bhagavad Gita 2.62 and 2.63 · translated by Swami Swarupananda, 1909',
     'body': ['Object → attachment → longing → anger → delusion → loss of memory → ruin of discrimination.'], 'bodysize': 32},
    {'type': 'stack', 'label': 'J. Krishnamurti · his teaching in our words', 'title': 'The thinker\nand the observer', 'titlesize': 72, 'linesize': 40, 'cardgap': 24,
     'items': [['The thinker', 'Thought makes the thinker. Then the thinker says: these thoughts are mine.'],
               ['The observer', 'The one who watches the anger is made of the same thought as the anger.']],
     'note': 'The First and Last Freedom, 1954 · Freedom from the Known, 1969'},
    {'type': 'quote', 'teaching': True, 'label': 'Ramana Maharshi', 'quotesize': 74,
     'quote': 'The mind is nothing but thoughts.\nAnd the first of them\nis the thought “I”.',
     'source': 'His teaching in our words · Who Am I?', 'body': ['“I want this.” “I don’t like that.” Each one begins with I.'], 'bodysize': 38},
    {'type': 'quote', 'label': 'The Buddha', 'quotesize': 64,
     'quote': 'It is good to tame the mind, which is difficult to hold in and flighty, rushing wherever it listeth; a tamed mind brings happiness.',
     'source': 'Dhammapada, verse 35 · translated by F. Max Müller, 1881',
     'body': ['“Listeth” is old English for “likes”: the mind runs wherever it likes.'], 'bodysize': 36},
    {'type': 'rows', 'label': 'Try this', 'title': 'Watch the chain', 'titlesize': 84,
     'items': [['1', 'Notice a thought about something you want'], ['2', 'Watch it grow: liking, then longing'], ['3', 'See the first link, and let it pass']],
     'closing': 'Which link of the chain caught you this week? Tell us in the comments', 'closingsize': 38, 'note': 'Part 3 next: who is listening? · sutram.ca/newsletter'},
]

SLIDES3 = [
    {'type': 'cover', 'art': {'kind': 'mind', 'name': 'listen', 'size': 860}, 'motion': 'mind', 'secs': 16,
     'title': 'Who is\nlistening?', 'titlesize': 104, 'subtitle': 'Behind the mind · Part 3 of 3', 'subsize': 40},
    {'type': 'stack', 'label': 'One ladder, two books', 'title': 'Beyond the mind', 'titlesize': 76, 'linesize': 38, 'cardgap': 24,
     'items': [['Gita 3.42', '“The senses are said to be superior [to the body]; the mind is superior to the senses; the intellect is superior to the mind; and that which is superior to the intellect is he [the atman].”'],
               ['Katha 1.3.10', '“Beyond the senses are the objects, beyond the objects is the mind, beyond the mind is the intellect, beyond the intellect is the great Atman.”']],
     'note': 'Gita tr. Swami Swarupananda, 1909 · Katha tr. Swami Paramananda, 1919'},
    {'type': 'quote', 'label': 'The Katha Upanishad', 'quotesize': 54,
     'quote': 'Know the Atman (Self) as the lord of the chariot, and the body as the chariot. Know also the intellect to be the driver and mind the reins. The senses are called the horses; the sense objects are the roads…',
     'source': 'Katha Upanishad 1.3.3 and 1.3.4 · translated by Swami Paramananda, 1919',
     'body': ['The mind is the reins. The one who holds them is someone else.'], 'bodysize': 36},
    {'type': 'stack', 'label': 'The Kena Upanishad', 'title': 'The mind of the mind', 'titlesize': 76, 'linesize': 38, 'cardgap': 24,
     'items': [['1.2', '“It is the ear of the ear, the mind of the mind, the speech of the speech, the life of the life, the eye of the eye.”'],
               ['1.5', '“That which cannot be thought by mind, but by which, they say, mind is able to think: know that alone to be the Brahman, not this which people worship here.”']],
     'body': ['Brahman: the one reality behind everything.'], 'bodysize': 32, 'note': 'Kena Upanishad, part 1 · translated by Swami Paramananda, 1919'},
    {'type': 'quote', 'teaching': True, 'label': 'Ramana Maharshi', 'quotesize': 74,
     'quote': 'When a thought comes, ask:\nto whom did it come?\nTo me. Then ask: who am I?',
     'source': 'His teaching in our words · Who Am I?', 'body': ['The same question as the song: who is listening?'], 'bodysize': 38},
    {'type': 'rows', 'label': 'And you?', 'title': 'You are the witness', 'titlesize': 84, 'keyw': 236,
     'items': [['Mahat', 'universal intelligence. It knows.'], ['Ahamkara', 'the I. It says “I” and “mine”.'],
               ['Manas', 'the mind. It keeps and replays.'], ['Purusha', 'the seer, pure consciousness.\nIt only watches.']],
     'closing': 'The song plays in the mind. The one watching it is you.', 'closingsize': 42,
     'note': 'Samkhya Karika of Ishvarakrishna · verses 19, 23, 24, 27, 33'},
    {'type': 'rows', 'label': 'Try this', 'title': 'Watch a thought', 'titlesize': 84,
     'items': [['1', 'Sit still for one minute'], ['2', 'When a thought comes, watch it the way you watched the song'], ['3', 'Then ask: who is watching?']],
     'closing': 'What did you notice? Tell us in the comments', 'closingsize': 38, 'note': 'Weekly newsletter · sutram.ca/newsletter'},
]

SPEC1 = {'id': PID, 'look': 'day', 'kicker': 'Self-inquiry · The mind', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES1}
SPEC2 = {'id': PID2, 'look': 'day', 'kicker': 'Self-inquiry · The mind', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES2}
SPEC3 = {'id': PID3, 'look': 'day', 'kicker': 'Self-inquiry · The mind', 'border': 'arcs', 'foot': 'word', 'slides': SLIDES3}

CAPTION1 = """A song gets stuck in your head. Where is it playing? (Part 1 of 3)

The tune, the words, the singer's voice, the beat. Hours later it plays again, exactly as you heard it. You never pressed record.

A cassette player does this. So does your phone. The mind did it first: it takes in an impression, keeps it as it is, and plays it back.

It plays on its own. While you cook, drive or try to sleep, a smell, a word or a face sets off an old moment again. Nobody pressed play.

And thoughts arrive the same way. I want this. I don't like that. I am doing this. They come up the way the song did, and we call them mine.

Krishnamurti taught that thought makes the thinker, and that the thinker then calls the thoughts his.

We think with this mind, choose with it, like and dislike with it, every moment. Do we know what it is? Or where a thought comes from?

Try this. When a song plays in your head, let it play. Listen closely: the voice, the beat, the words. Then ask: who is listening?

Part 2 comes next, with how the mind works in the teachers' own words.

What song is playing in your head right now? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#selfinquiry #mind #awareness #meditation #sutram"""

CAPTION2 = """How does the mind work? (Part 2 of 3)

In part 1, a song stuck in your head showed the mind at work. Here is how the teachers describe what it does.

Patanjali (Yoga Sutras): the mind-stuff takes forms (1.2), memory holds images as they were (1.11), egoism takes the instrument of seeing for the seer (2.6), attachment dwells on pleasure and aversion on pain (2.7, 2.8)
Vivekananda: the mind is a lake and thoughts are its waves; the Self is the bottom, seen only when the water is calm
Krishna (Gita 2.14): pleasure and pain are born of the senses touching their objects, and they come and go
Krishna (Gita 3.27): nature does the acting, and the ego thinks, I am the doer
Krishna (Gita 2.62, 2.63): thinking of an object brings attachment, then longing, anger, delusion, loss of memory and the ruin of discrimination
Krishnamurti: thought makes the thinker, and the one who watches the anger is made of the same thought as the anger
Ramana Maharshi: the mind is nothing but thoughts, and the first of them is the thought I
The Buddha (Dhammapada 35): a tamed mind brings happiness

Try this. Notice a thought about something you want. Watch it grow into liking, then longing. See the first link, and let it pass.

Part 3 comes next: who is listening?

Which link of the chain caught you this week? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#selfinquiry #mind #bhagavadgita #yogasutras #sutram"""

CAPTION3 = """Who is listening? (Part 3 of 3)

A song plays in your head. The mind keeps it and plays it back, and the I calls it mine. Then who hears it?

The Gita (3.42) and the Katha Upanishad (1.3.10) draw the same ladder: the senses, then the mind, then the intellect, and beyond the intellect the Atman, the Self.
The Katha (1.3.3) gives the picture: the body is the chariot, the senses the horses, the mind the reins, and the Self the lord of the chariot.
The Kena Upanishad calls it the ear of the ear and the mind of the mind (1.2), that by which the mind is able to think (1.5).
And Ramana Maharshi asks us, when a thought comes, to ask to whom it came.

Samkhya maps the same layers: mahat, universal intelligence; ahamkara, the I that says I and mine; manas, the mind; and purusha, the seer, pure consciousness, which only watches (Samkhya Karika 19). You are that witness.

Try this. Sit still for one minute. When a thought comes, watch it the way you watched the song. Then ask: who is watching?

What did you notice? Tell us in the comments.

Ask your own question at asksutram.com
Weekly newsletter: sutram.ca/newsletter

#selfinquiry #upanishads #samkhya #witness #sutram"""

if __name__ == '__main__':
    for pid, spec, cap in ((PID, SPEC1, CAPTION1), (PID2, SPEC2, CAPTION2), (PID3, SPEC3, CAPTION3)):
        json.dump(spec, open(os.path.join(REPO, 'specs', f'{pid}.json'), 'w'), indent=1, ensure_ascii=False)
        open(os.path.join(REPO, 'captions', f'{pid}.txt'), 'w').write(cap)
        print(pid, len(spec['slides']), 'slides: spec and caption written')
