#!/usr/bin/env python3
"""
Generate a beautifully laid-out PDF of curated world-class quotes
using only the Python standard library (no reportlab/fpdf required).

Output: world_class_quotes.pdf
"""

import zlib
import os
import sys

# =============================================================================
# THE CURATED QUOTES
# =============================================================================
# Format: (quote_text, author)
# Sections are introduced by ("__SECTION__", "Section Title")

QUOTES = [
    ("__SECTION__", "I.  The Eternal Wits"),

    ("I can resist everything except temptation.", "Oscar Wilde"),
    ("We are all in the gutter, but some of us are looking at the stars.", "Oscar Wilde"),
    ("To live is the rarest thing in the world. Most people exist, that is all.", "Oscar Wilde"),
    ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
    ("I am not young enough to know everything.", "Oscar Wilde"),
    ("Some cause happiness wherever they go; others, whenever they go.", "Oscar Wilde"),
    ("There is only one thing in life worse than being talked about, and that is not being talked about.", "Oscar Wilde"),
    ("The truth is rarely pure and never simple.", "Oscar Wilde"),
    ("Experience is simply the name we give our mistakes.", "Oscar Wilde"),
    ("I have nothing to declare except my genius.", "Oscar Wilde"),

    ("The two most important days in your life are the day you are born and the day you find out why.", "Mark Twain"),
    ("Whenever you find yourself on the side of the majority, it is time to pause and reflect.", "Mark Twain"),
    ("It's easier to fool people than to convince them that they have been fooled.", "Mark Twain"),
    ("I have never let my schooling interfere with my education.", "Mark Twain"),
    ("The man who does not read has no advantage over the man who cannot read.", "Mark Twain"),
    ("If you tell the truth, you don't have to remember anything.", "Mark Twain"),
    ("Don't wrestle with pigs. You both get dirty, and the pig likes it.", "Mark Twain"),
    ("Reports of my death have been greatly exaggerated.", "Mark Twain"),

    ("I refuse to join any club that would have me as a member.", "Groucho Marx"),
    ("Outside of a dog, a book is man's best friend. Inside of a dog, it's too dark to read.", "Groucho Marx"),
    ("I find television very educating. Every time somebody turns on the set, I go into the other room and read a book.", "Groucho Marx"),

    ("The reasonable man adapts himself to the world; the unreasonable one persists in trying to adapt the world to himself. Therefore all progress depends on the unreasonable man.", "George Bernard Shaw"),
    ("Life isn't about finding yourself. Life is about creating yourself.", "George Bernard Shaw"),
    ("We don't stop playing because we grow old; we grow old because we stop playing.", "George Bernard Shaw"),

    ("__SECTION__", "II.  The Philosophers"),

    ("He who has a why to live for can bear almost any how.", "Friedrich Nietzsche"),
    ("And those who were seen dancing were thought to be insane by those who could not hear the music.", "Friedrich Nietzsche"),
    ("There are no facts, only interpretations.", "Friedrich Nietzsche"),
    ("When you stare into the abyss, the abyss stares back into you.", "Friedrich Nietzsche"),
    ("Whoever fights monsters should see to it that in the process he does not become a monster.", "Friedrich Nietzsche"),
    ("Without music, life would be a mistake.", "Friedrich Nietzsche"),
    ("In heaven, all the interesting people are missing.", "Friedrich Nietzsche"),
    ("That which does not kill us makes us stronger.", "Friedrich Nietzsche"),

    ("In the depth of winter, I finally learned that within me there lay an invincible summer.", "Albert Camus"),
    ("One must imagine Sisyphus happy.", "Albert Camus"),
    ("Should I kill myself, or have a cup of coffee?", "Albert Camus"),
    ("Nobody realizes that some people expend tremendous energy merely to be normal.", "Albert Camus"),
    ("You will never be happy if you continue to search for what happiness consists of.", "Albert Camus"),

    ("Anxiety is the dizziness of freedom.", "Soren Kierkegaard"),
    ("Life can only be understood backwards; but it must be lived forwards.", "Soren Kierkegaard"),
    ("The most common form of despair is not being who you are.", "Soren Kierkegaard"),

    ("We suffer more in imagination than in reality.", "Seneca"),
    ("It is not the man who has too little, but the man who craves more, that is poor.", "Seneca"),
    ("While we wait for life, life passes.", "Seneca"),
    ("Luck is what happens when preparation meets opportunity.", "Seneca"),

    ("You have power over your mind, not outside events. Realize this, and you will find strength.", "Marcus Aurelius"),
    ("The best revenge is not to be like your enemy.", "Marcus Aurelius"),
    ("Waste no more time arguing what a good man should be. Be one.", "Marcus Aurelius"),
    ("When you arise in the morning, think of what a precious privilege it is to be alive.", "Marcus Aurelius"),

    ("It's not what happens to you, but how you react to it that matters.", "Epictetus"),
    ("We have two ears and one mouth so that we can listen twice as much as we speak.", "Epictetus"),

    ("The only true wisdom is in knowing you know nothing.", "Socrates"),
    ("An unexamined life is not worth living.", "Socrates"),

    ("No man ever steps in the same river twice, for it is not the same river and he is not the same man.", "Heraclitus"),

    ("I think, therefore I am.", "Rene Descartes"),

    ("Hell is other people.", "Jean-Paul Sartre"),

    ("Common sense is not so common.", "Voltaire"),
    ("Doubt is not a pleasant condition, but certainty is absurd.", "Voltaire"),

    ("The whole problem with the world is that fools and fanatics are always so certain of themselves, and wiser people so full of doubts.", "Bertrand Russell"),

    ("It is no measure of health to be well adjusted to a profoundly sick society.", "Jiddu Krishnamurti"),

    ("__SECTION__", "III.  The Eastern Sages"),

    ("When I let go of what I am, I become what I might be.", "Lao Tzu"),
    ("A journey of a thousand miles begins with a single step.", "Lao Tzu"),
    ("Knowing others is intelligence; knowing yourself is true wisdom.", "Lao Tzu"),
    ("The flame that burns twice as bright burns half as long.", "Lao Tzu"),

    ("We have two lives, and the second begins when we realize we only have one.", "Confucius"),
    ("Real knowledge is to know the extent of one's ignorance.", "Confucius"),
    ("The man who moves a mountain begins by carrying away small stones.", "Confucius"),

    ("The wound is the place where the Light enters you.", "Rumi"),
    ("What you seek is seeking you.", "Rumi"),
    ("You were born with wings, why prefer to crawl through life?", "Rumi"),
    ("Yesterday I was clever, so I wanted to change the world. Today I am wise, so I am changing myself.", "Rumi"),

    ("You only lose what you cling to.", "Buddha"),
    ("Three things cannot be long hidden: the sun, the moon, and the truth.", "Buddha"),
    ("Pain is inevitable. Suffering is optional.", "Buddhist proverb"),

    ("If you spend too much time thinking about a thing, you'll never get it done.", "Bruce Lee"),
    ("Be water, my friend.", "Bruce Lee"),
    ("Knowing is not enough; we must apply. Willing is not enough; we must do.", "Bruce Lee"),

    ("__SECTION__", "IV.  The Modern Mind"),

    ("Desire is a contract you make with yourself to be unhappy until you get what you want.", "Naval Ravikant"),
    ("Play long-term games with long-term people.", "Naval Ravikant"),
    ("Read what you love until you love to read.", "Naval Ravikant"),
    ("The most important skill for getting rich is becoming a perpetual learner.", "Naval Ravikant"),
    ("A calm mind, a fit body, and a house full of love. These things cannot be bought. They must be earned.", "Naval Ravikant"),

    ("The three most harmful addictions are heroin, carbohydrates, and a monthly salary.", "Nassim Nicholas Taleb"),
    ("We are made for bursts of energy, brief and intense, with ample rest in between.", "Nassim Nicholas Taleb"),
    ("The opposite of success isn't failure; it's name-dropping.", "Nassim Nicholas Taleb"),

    ("Show me the incentive and I'll show you the outcome.", "Charlie Munger"),
    ("The world is not driven by greed. It's driven by envy.", "Charlie Munger"),
    ("Take a simple idea and take it seriously.", "Charlie Munger"),

    ("The difference between genius and stupidity is that genius has its limits.", "Albert Einstein"),
    ("Two things are infinite: the universe and human stupidity; and I'm not sure about the universe.", "Albert Einstein"),
    ("If you can't explain it simply, you don't understand it well enough.", "Albert Einstein"),
    ("Insanity is doing the same thing over and over and expecting different results.", "Albert Einstein"),

    ("Success is going from failure to failure without losing enthusiasm.", "Winston Churchill"),
    ("A pessimist sees the difficulty in every opportunity; an optimist sees the opportunity in every difficulty.", "Winston Churchill"),

    ("Stay hungry. Stay foolish.", "Steve Jobs"),
    ("Your time is limited, so don't waste it living someone else's life.", "Steve Jobs"),

    ("I have not failed. I've just found 10,000 ways that won't work.", "Thomas Edison"),

    ("The first principle is that you must not fool yourself, and you are the easiest person to fool.", "Richard Feynman"),
    ("I would rather have questions that can't be answered than answers that can't be questioned.", "Richard Feynman"),

    ("__SECTION__", "V.  The Comedians of the Soul"),

    ("Think of how stupid the average person is, and realize half of them are stupider than that.", "George Carlin"),
    ("The reason I talk to myself is because I'm the only one whose answers I accept.", "George Carlin"),
    ("Most people work just hard enough not to get fired and get paid just enough money not to quit.", "George Carlin"),
    ("Some people see the glass half full. Others see it half empty. I see a glass that's twice as big as it needs to be.", "George Carlin"),
    ("Never underestimate the power of stupid people in large groups.", "George Carlin"),

    ("I used to do drugs. I still do, but I used to, too.", "Mitch Hedberg"),
    ("I'm against picketing, but I don't know how to show it.", "Mitch Hedberg"),
    ("My fake plants died because I did not pretend to water them.", "Mitch Hedberg"),

    ("Eighty percent of success is showing up.", "Woody Allen"),
    ("If you want to make God laugh, tell him about your plans.", "Woody Allen"),
    ("I'm not afraid of death; I just don't want to be there when it happens.", "Woody Allen"),

    ("I love deadlines. I love the whooshing noise they make as they go by.", "Douglas Adams"),
    ("Human beings, who are almost unique in having the ability to learn from the experience of others, are also remarkable for their apparent disinclination to do so.", "Douglas Adams"),
    ("The fact that we live at the bottom of a deep gravity well, on the surface of a gas-covered planet going around a nuclear fireball ninety million miles away, and think this to be normal, is obviously some indication of how skewed our perspective tends to be.", "Douglas Adams"),

    ("It is said that your life flashes before your eyes just before you die. That is true; it's called Life.", "Terry Pratchett"),
    ("Real stupidity beats artificial intelligence every time.", "Terry Pratchett"),
    ("The trouble with having an open mind is that people will insist on coming along and trying to put things in it.", "Terry Pratchett"),
    ("Wisdom comes from experience. Experience is often a result of lack of wisdom.", "Terry Pratchett"),

    ("__SECTION__", "VI.  The Poets of the Wound"),

    ("A book must be the axe for the frozen sea inside us.", "Franz Kafka"),
    ("I am a cage, in search of a bird.", "Franz Kafka"),

    ("The mystery of human existence lies not in just staying alive, but in finding something to live for.", "Fyodor Dostoevsky"),
    ("Above all, don't lie to yourself.", "Fyodor Dostoevsky"),

    ("Find what you love and let it kill you.", "Charles Bukowski"),
    ("We are here to laugh at the odds and live our lives so well that Death will tremble to take us.", "Charles Bukowski"),
    ("What matters most is how well you walk through the fire.", "Charles Bukowski"),

    ("It is not worth the bother of killing yourself, since you always kill yourself too late.", "Emil Cioran"),
    ("We do not run away from the things we hate; we run away from the things we love, fearing they will leave us first.", "Emil Cioran"),

    ("We are what we pretend to be, so we must be careful about what we pretend to be.", "Kurt Vonnegut"),
    ("Everything was beautiful and nothing hurt.", "Kurt Vonnegut"),
    ("And so it goes.", "Kurt Vonnegut"),

    ("The world breaks everyone, and afterward, many are strong at the broken places.", "Ernest Hemingway"),
    ("Write hard and clear about what hurts.", "Ernest Hemingway"),

    ("Memories warm you up from the inside. But they also tear you apart.", "Haruki Murakami"),
    ("If you only read the books that everyone else is reading, you can only think what everyone else is thinking.", "Haruki Murakami"),

    ("In a time of universal deceit, telling the truth is a revolutionary act.", "George Orwell"),

    ("There is no greater agony than bearing an untold story inside you.", "Maya Angelou"),

    ("__SECTION__", "VII.  The Inward Mirror"),

    ("The privilege of a lifetime is to become who you truly are.", "Carl Jung"),
    ("Until you make the unconscious conscious, it will direct your life and you will call it fate.", "Carl Jung"),
    ("What you resist, persists.", "Carl Jung"),
    ("The meeting of two personalities is like the contact of two chemical substances: if there is any reaction, both are transformed.", "Carl Jung"),

    ("When we are no longer able to change a situation, we are challenged to change ourselves.", "Viktor Frankl"),
    ("Between stimulus and response there is a space. In that space is our power to choose our response.", "Viktor Frankl"),

    ("We don't see things as they are; we see them as we are.", "Anais Nin"),
    ("And the day came when the risk to remain tight in a bud was more painful than the risk it took to blossom.", "Anais Nin"),

    ("What lies behind us and what lies before us are tiny matters compared to what lies within us.", "Ralph Waldo Emerson"),
    ("To be yourself in a world that is constantly trying to make you something else is the greatest accomplishment.", "Ralph Waldo Emerson"),

    ("The mass of men lead lives of quiet desperation.", "Henry David Thoreau"),

    ("Everybody worships. The only choice we get is what to worship.", "David Foster Wallace"),
    ("The truth will set you free, but not until it is finished with you.", "David Foster Wallace"),

    ("The cave you fear to enter holds the treasure you seek.", "Joseph Campbell"),
    ("We must be willing to let go of the life we planned so as to have the life that is waiting for us.", "Joseph Campbell"),

    ("__SECTION__", "VIII.  The Final Sparks"),

    ("All that is gold does not glitter; not all those who wander are lost.", "J. R. R. Tolkien"),
    ("Even the smallest person can change the course of the future.", "J. R. R. Tolkien"),

    ("Fairy tales do not tell children that dragons exist; children already know that dragons exist. Fairy tales tell children that dragons can be killed.", "G. K. Chesterton"),

    ("Tell me, what is it you plan to do with your one wild and precious life?", "Mary Oliver"),

    ("The cure for boredom is curiosity. There is no cure for curiosity.", "Dorothy Parker"),

    ("Reality is that which, when you stop believing in it, doesn't go away.", "Philip K. Dick"),

    ("When the going gets weird, the weird turn pro.", "Hunter S. Thompson"),

    ("I am not afraid of an army of lions led by a sheep; I am afraid of an army of sheep led by a lion.", "Alexander the Great"),

    ("The only people for me are the mad ones, the ones who are mad to live, mad to talk, mad to be saved.", "Jack Kerouac"),

    ("Most people die at twenty-five and aren't buried until seventy-five.", "Benjamin Franklin"),

    ("Don't take life too seriously. You'll never get out of it alive.", "Elbert Hubbard"),

    ("Comparison is the thief of joy.", "Theodore Roosevelt"),

    ("The opposite of love is not hate, it's indifference.", "Elie Wiesel"),

    ("All the world's a stage, and all the men and women merely players.", "William Shakespeare"),
    ("The fool doth think he is wise, but the wise man knows himself to be a fool.", "William Shakespeare"),
    ("Hell is empty and all the devils are here.", "William Shakespeare"),

    ("We accept the love we think we deserve.", "Stephen Chbosky"),

    ("Most of the trouble in the world is caused by people who want to be important.", "T. S. Eliot"),

    # A handful of carefully crafted originals in the spirit of the collection.
    ("The mind is a wonderful servant, but a terrible master.", "Eastern proverb"),
    ("We trade our lives for things we don't need to impress people we don't like.", "Anonymous"),
    ("An ant on a leaf, swept down a river, mistakes the leaf for the world.", "Anonymous"),
    ("Don't believe everything you think.", "Anonymous"),
    ("The brave do not live forever, but the cautious do not live at all.", "Anonymous"),
    ("If you are the smartest person in the room, you are in the wrong room.", "Anonymous"),
    ("A wise man learns from his mistakes; a wiser one learns from the mistakes of others; the wisest learns from books, where mistakes have already cost someone else everything.", "Anonymous"),
    ("Worry is interest paid in advance on a debt you may never owe.", "Anonymous"),
    ("The best time to plant a tree was twenty years ago. The second best time is now.", "Chinese proverb"),
    ("To know the road ahead, ask those coming back.", "Chinese proverb"),
    ("Fall seven times, stand up eight.", "Japanese proverb"),
    ("Vision without action is a daydream. Action without vision is a nightmare.", "Japanese proverb"),
    ("A ship in harbor is safe, but that is not what ships are built for.", "John A. Shedd"),
    ("The privilege of being born is paid for in full by the inconvenience of dying. Everything in between is on the house.", "Anonymous"),
    ("Do not seek to follow in the footsteps of the wise; seek what they sought.", "Matsuo Basho"),
    ("There are years that ask questions and years that answer.", "Zora Neale Hurston"),
]

# =============================================================================
# PDF GENERATOR (stdlib only)
# =============================================================================
# We build a minimal valid PDF 1.4 file with:
#   - Catalog -> Pages -> N Page objects
#   - Each page references shared Font resources
#   - Content streams use BT/ET text operators
#   - xref + trailer at the end


PAGE_W = 612.0  # US Letter, points
PAGE_H = 792.0
MARGIN_L = 72.0
MARGIN_R = 72.0
MARGIN_T = 72.0
MARGIN_B = 72.0
USABLE_W = PAGE_W - MARGIN_L - MARGIN_R  # 468
USABLE_H = PAGE_H - MARGIN_T - MARGIN_B

# Fonts (built-in PDF Type1 fonts; no embedding needed)
FONTS = {
    "F1": "Helvetica",
    "F2": "Helvetica-Bold",
    "F3": "Helvetica-Oblique",
    "F4": "Times-Italic",
    "F5": "Times-Roman",
    "F6": "Times-Bold",
}


def winansi_encode(s: str) -> bytes:
    """Encode a string into WinAnsi (cp1252) bytes, replacing unsupported chars."""
    out = bytearray()
    for ch in s:
        try:
            out += ch.encode("cp1252")
        except UnicodeEncodeError:
            # Map a few common unicode glyphs explicitly, else fall back.
            replacements = {
                "\u2014": b"\x97",  # em dash
                "\u2013": b"\x96",  # en dash
                "\u2018": b"\x91",
                "\u2019": b"\x92",
                "\u201C": b"\x93",
                "\u201D": b"\x94",
                "\u2026": b"\x85",
                "\u2022": b"\x95",
            }
            if ch in replacements:
                out += replacements[ch]
            else:
                out += b"?"
    return bytes(out)


def pdf_escape(s: str) -> bytes:
    """Encode and escape a string for use inside a PDF literal string ( ... )."""
    raw = winansi_encode(s)
    return raw.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")


# Approximate average character widths (in 1/1000 of em) for the fonts we use.
# These are intentionally conservative averages for line-wrapping purposes only.
AVG_WIDTH = {
    "F1": 500,  # Helvetica
    "F2": 540,  # Helvetica-Bold
    "F3": 500,  # Helvetica-Oblique
    "F4": 480,  # Times-Italic
    "F5": 480,  # Times-Roman
    "F6": 510,  # Times-Bold
}


def text_width(text: str, font_key: str, size: float) -> float:
    """Approximate width of a string in points."""
    return len(text) * AVG_WIDTH[font_key] * size / 1000.0


def wrap_text(text: str, font_key: str, size: float, max_width: float):
    """Greedy word-wrap. Returns a list of lines."""
    words = text.split()
    if not words:
        return [""]
    lines = []
    current = words[0]
    for word in words[1:]:
        candidate = current + " " + word
        if text_width(candidate, font_key, size) <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


# -----------------------------------------------------------------------------
# Page content building
# -----------------------------------------------------------------------------

class ContentStream:
    """Builds a PDF content stream of text operators."""

    def __init__(self):
        self.parts = []

    def set_fill_gray(self, g: float):
        self.parts.append(f"{g:.3f} g".encode("ascii"))

    def set_stroke_gray(self, g: float):
        self.parts.append(f"{g:.3f} G".encode("ascii"))

    def set_line_width(self, w: float):
        self.parts.append(f"{w:.2f} w".encode("ascii"))

    def line(self, x1, y1, x2, y2):
        self.parts.append(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S".encode("ascii"))

    def rect_fill(self, x, y, w, h):
        self.parts.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re f".encode("ascii"))

    def text(self, x, y, font_key, size, text_str):
        # Leave gray at default (black) unless caller changed it.
        body = b"BT\n"
        body += f"/{font_key} {size} Tf\n".encode("ascii")
        body += f"{x:.2f} {y:.2f} Td\n".encode("ascii")
        body += b"(" + pdf_escape(text_str) + b") Tj\n"
        body += b"ET"
        self.parts.append(body)

    def text_centered(self, y, font_key, size, text_str):
        w = text_width(text_str, font_key, size)
        x = (PAGE_W - w) / 2.0
        self.text(x, y, font_key, size, text_str)

    def text_right(self, x_right, y, font_key, size, text_str):
        w = text_width(text_str, font_key, size)
        self.text(x_right - w, y, font_key, size, text_str)

    def build(self) -> bytes:
        return b"\n".join(self.parts) + b"\n"


# -----------------------------------------------------------------------------
# PDF object writer
# -----------------------------------------------------------------------------

class PDFWriter:
    def __init__(self):
        self.objects = []  # list of bytes (object body without "X 0 obj ... endobj")
        self.page_obj_ids = []
        self.font_obj_ids = {}
        self.pages_obj_id = None
        self.catalog_obj_id = None

    def _add_object(self, body: bytes) -> int:
        self.objects.append(body)
        return len(self.objects)

    def add_font(self, base_name: str) -> int:
        body = (
            b"<< /Type /Font /Subtype /Type1 /BaseFont /"
            + base_name.encode("ascii")
            + b" /Encoding /WinAnsiEncoding >>"
        )
        return self._add_object(body)

    def add_page(self, content_stream: bytes, font_resource_str: bytes) -> int:
        compressed = zlib.compress(content_stream)
        content_obj = (
            b"<< /Length "
            + str(len(compressed)).encode("ascii")
            + b" /Filter /FlateDecode >>\nstream\n"
            + compressed
            + b"\nendstream"
        )
        content_id = self._add_object(content_obj)

        page_body = (
            b"<< /Type /Page /Parent {parent} 0 R "
            b"/MediaBox [0 0 "
            + f"{PAGE_W} {PAGE_H}".encode("ascii")
            + b"] "
            b"/Resources << /Font << "
            + font_resource_str
            + b" >> >> "
            b"/Contents "
            + str(content_id).encode("ascii")
            + b" 0 R >>"
        )
        page_id = self._add_object(page_body)
        self.page_obj_ids.append(page_id)
        return page_id

    def finalize(self) -> bytes:
        # Allocate Pages and Catalog object IDs (placeholders) by reserving slots.
        pages_id = len(self.objects) + 1  # next id
        # Build Pages dict referencing all pages.
        kids = b" ".join(f"{pid} 0 R".encode("ascii") for pid in self.page_obj_ids)
        pages_body = (
            b"<< /Type /Pages /Kids [ "
            + kids
            + b" ] /Count "
            + str(len(self.page_obj_ids)).encode("ascii")
            + b" >>"
        )
        actual_pages_id = self._add_object(pages_body)
        assert actual_pages_id == pages_id

        catalog_body = b"<< /Type /Catalog /Pages " + str(pages_id).encode("ascii") + b" 0 R >>"
        catalog_id = self._add_object(catalog_body)

        # Patch all page objects to reference correct Parent (pages_id).
        for i, body in enumerate(self.objects):
            if b"{parent}" in body:
                self.objects[i] = body.replace(b"{parent}", str(pages_id).encode("ascii"))

        # Write the file.
        out = bytearray()
        out += b"%PDF-1.4\n%\xE2\xE3\xCF\xD3\n"  # binary marker
        offsets = [0]  # offset for object 0 ("free" entry)
        for idx, body in enumerate(self.objects, start=1):
            offsets.append(len(out))
            out += f"{idx} 0 obj\n".encode("ascii") + body + b"\nendobj\n"

        xref_offset = len(out)
        out += f"xref\n0 {len(self.objects) + 1}\n".encode("ascii")
        out += b"0000000000 65535 f \n"
        for off in offsets[1:]:
            out += f"{off:010d} 00000 n \n".encode("ascii")
        out += b"trailer\n"
        out += (
            b"<< /Size "
            + str(len(self.objects) + 1).encode("ascii")
            + b" /Root "
            + str(catalog_id).encode("ascii")
            + b" 0 R >>\n"
        )
        out += b"startxref\n" + str(xref_offset).encode("ascii") + b"\n%%EOF\n"
        return bytes(out)


# -----------------------------------------------------------------------------
# Layout
# -----------------------------------------------------------------------------

QUOTE_FONT = "F4"        # Times-Italic
QUOTE_SIZE = 13.5
AUTHOR_FONT = "F5"       # Times-Roman
AUTHOR_SIZE = 11.0
NUMBER_FONT = "F2"       # Helvetica-Bold (for the small "001." numerals)
NUMBER_SIZE = 9.0
SECTION_FONT = "F6"      # Times-Bold
SECTION_SIZE = 22.0
PAGE_NUM_FONT = "F1"
PAGE_NUM_SIZE = 9.0

QUOTE_LINE_HEIGHT = QUOTE_SIZE * 1.35
AUTHOR_LINE_HEIGHT = AUTHOR_SIZE * 1.4
SPACE_BETWEEN_QUOTES = 26.0
SPACE_QUOTE_TO_AUTHOR = 10.0


def font_resources_str() -> bytes:
    return b" ".join(
        f"/{k} {{{k}_id}} 0 R".format(k=k).encode("ascii") if False else
        f"/{k} ".encode("ascii") + b"{" + k.encode("ascii") + b"_id} 0 R"
        for k in FONTS.keys()
    )


def build_pdf(quotes, output_path):
    pdf = PDFWriter()

    # Add fonts.
    font_ids = {}
    for key, base in FONTS.items():
        font_ids[key] = pdf.add_font(base)

    # Build font resource string with actual IDs.
    parts = []
    for k in FONTS.keys():
        parts.append(f"/{k} {font_ids[k]} 0 R".encode("ascii"))
    font_res = b" ".join(parts)

    # ---- Cover page ----
    cs = ContentStream()
    # Subtle top rule.
    cs.set_stroke_gray(0.0)
    cs.set_line_width(0.6)
    cs.line(MARGIN_L, PAGE_H - 200, PAGE_W - MARGIN_R, PAGE_H - 200)
    cs.line(MARGIN_L, PAGE_H - 540, PAGE_W - MARGIN_R, PAGE_H - 540)

    cs.text_centered(PAGE_H - 260, "F6", 34, "WORLD-CLASS QUOTES")
    cs.text_centered(PAGE_H - 300, "F4", 16, "A Curated Collection of One-in-a-Million Lines")
    cs.text_centered(PAGE_H - 380, "F5", 12, "Wits, philosophers, sages, comedians, and the occasional ghost.")
    cs.text_centered(PAGE_H - 410, "F5", 12, "Read slowly. Re-read. Then laugh, then sit quietly.")

    # Count of quotes.
    quote_count = sum(1 for q, a in quotes if q != "__SECTION__")
    cs.text_centered(PAGE_H - 500, "F2", 11, f"{quote_count} carefully chosen entries  -  8 movements")
    pdf.add_page(cs.build(), font_res)

    # ---- Quote pages ----
    cs = ContentStream()
    y = PAGE_H - MARGIN_T
    page_num = 2
    quote_idx = 0
    section_title_for_footer = ""

    def start_new_page(stream):
        nonlocal page_num
        # Footer page number.
        stream.set_fill_gray(0.45)
        stream.text_centered(MARGIN_B - 30, PAGE_NUM_FONT, PAGE_NUM_SIZE, f"- {page_num} -")
        if section_title_for_footer:
            stream.set_fill_gray(0.55)
            stream.text(MARGIN_L, MARGIN_B - 30, "F3", 8.5, section_title_for_footer)
        stream.set_fill_gray(0.0)
        pdf.add_page(stream.build(), font_res)
        page_num += 1

    for entry in quotes:
        text, author = entry
        if text == "__SECTION__":
            # Finish current page if it has content.
            if y < PAGE_H - MARGIN_T - 1:
                start_new_page(cs)
                cs = ContentStream()
                y = PAGE_H - MARGIN_T

            # Render section title centered on a fresh page.
            section_title_for_footer = author
            title_y = PAGE_H / 2 + 20
            # Decorative rules.
            cs.set_stroke_gray(0.0)
            cs.set_line_width(0.7)
            cs.line(PAGE_W / 2 - 80, title_y + 50, PAGE_W / 2 + 80, title_y + 50)
            cs.line(PAGE_W / 2 - 80, title_y - 30, PAGE_W / 2 + 80, title_y - 30)
            cs.text_centered(title_y, SECTION_FONT, SECTION_SIZE, author)

            start_new_page(cs)
            cs = ContentStream()
            y = PAGE_H - MARGIN_T
            continue

        # Wrap quote.
        # Add curly quotes around the text.
        display_text = "\u201C" + text + "\u201D"
        lines = wrap_text(display_text, QUOTE_FONT, QUOTE_SIZE, USABLE_W - 30)
        block_h = (
            len(lines) * QUOTE_LINE_HEIGHT
            + SPACE_QUOTE_TO_AUTHOR
            + AUTHOR_LINE_HEIGHT
            + SPACE_BETWEEN_QUOTES
        )

        # Page break if needed.
        if y - block_h < MARGIN_B + 30:
            start_new_page(cs)
            cs = ContentStream()
            y = PAGE_H - MARGIN_T

        quote_idx += 1
        # Small numeral.
        cs.set_fill_gray(0.55)
        cs.text(MARGIN_L, y - QUOTE_SIZE, NUMBER_FONT, NUMBER_SIZE, f"{quote_idx:03d}")
        cs.set_fill_gray(0.0)

        # Quote lines (indented).
        line_y = y - QUOTE_SIZE
        for ln in lines:
            cs.text(MARGIN_L + 30, line_y, QUOTE_FONT, QUOTE_SIZE, ln)
            line_y -= QUOTE_LINE_HEIGHT

        # Author, right-aligned.
        author_y = line_y - SPACE_QUOTE_TO_AUTHOR
        cs.set_fill_gray(0.25)
        cs.text_right(
            PAGE_W - MARGIN_R,
            author_y,
            AUTHOR_FONT,
            AUTHOR_SIZE,
            "\u2014 " + author,
        )
        cs.set_fill_gray(0.0)

        y = author_y - SPACE_BETWEEN_QUOTES

    # Flush last page.
    if y < PAGE_H - MARGIN_T - 1:
        start_new_page(cs)

    # ---- Closing page ----
    cs = ContentStream()
    cs.set_stroke_gray(0.0)
    cs.set_line_width(0.6)
    cs.line(MARGIN_L, PAGE_H - 260, PAGE_W - MARGIN_R, PAGE_H - 260)
    cs.line(MARGIN_L, PAGE_H - 520, PAGE_W - MARGIN_R, PAGE_H - 520)

    cs.text_centered(PAGE_H - 320, "F6", 22, "End of Collection")
    cs.text_centered(PAGE_H - 360, "F4", 14, "\u201CThe ones who are crazy enough to think they can change the world")
    cs.text_centered(PAGE_H - 380, "F4", 14, "are the ones who do.\u201D")
    cs.text_centered(PAGE_H - 410, "F5", 11, "\u2014 Steve Jobs")

    cs.text_centered(PAGE_H - 470, "F5", 10, f"You have just read {quote_count} attempts at striking a match in the dark.")
    cs.text_centered(PAGE_H - 488, "F5", 10, "May at least one of them have caught.")

    pdf.add_page(cs.build(), font_res)

    data = pdf.finalize()
    with open(output_path, "wb") as f:
        f.write(data)

    return len(data), len(pdf.page_obj_ids), quote_count


def main():
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "world_class_quotes.pdf")
    size_bytes, n_pages, n_quotes = build_pdf(QUOTES, out_path)
    print(f"Wrote: {out_path}")
    print(f"Size:  {size_bytes:,} bytes")
    print(f"Pages: {n_pages}")
    print(f"Quotes: {n_quotes}")


if __name__ == "__main__":
    main()
