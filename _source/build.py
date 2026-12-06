#!/usr/bin/env python3
"""Builds jonhutchinson.com into ../site. Edit the settings below, then run: python3 build.py"""
import os, shutil, sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(SRC), "site")

# ---- Settings -------------------------------------------------------------
EMAIL = os.environ.get("SITE_EMAIL")      # the enquiry address shown on the Contact page; set it before building
BUY = "https://www.routledge.com/Building-Belonging-in-Schools-Cultivating-Classrooms-of-Connection/Hutchinson/p/book/9781041091981"
BUY_LABEL = "Order the book"
ANNOUNCE = "My new book is <i>Building Belonging in Schools</i>."
SUBSTACK = "https://jonhutchinson.substack.com"
SOCIAL = [("LinkedIn", "https://www.linkedin.com/in/jon-hutchinson-b3bbb568/"),
          ("X", "https://x.com/jon_hutchinson_"),
          ("Bluesky", "https://bsky.app/profile/jonhutchinson.bsky.social"),
          ("Substack", SUBSTACK)]
NAV = [("book.html", "The book"), ("speaking.html", "Speaking"), ("writing.html", "Writing"),
       ("about.html", "About"), ("contact.html", "Contact")]
# ---------------------------------------------------------------------------

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23005E43'/%3E%3Ccircle cx='17' cy='17' r='9' fill='%23FED116'/%3E%3C/svg%3E"
ART = '<img class="art" src="assets/book.webp" width="1000" height="1054" alt="The book Building Belonging in Schools: Cultivating Classrooms of Connection, by Jon Hutchinson. The cover shows a circle of jigsaw pieces with one piece being fitted in.">'

def circles(*specs):
    return "".join(f'<span class="c" aria-hidden="true" style="{s}"></span>' for s in specs)

SITE = "https://jonhutchinson.com"
PERSON = {"@context":"https://schema.org","@type":"Person","name":"Jon Hutchinson","alternateName":"Jon Brunskill","url":SITE+"/",
  "image":SITE+"/assets/stage.jpg","jobTitle":"Education writer and speaker",
  "sameAs":[u for n,u in SOCIAL]}
BOOK = {"@context":"https://schema.org","@type":"Book","name":"Building Belonging in Schools: Cultivating Classrooms of Connection",
  "author":{"@type":"Person","name":"Jon Hutchinson","url":SITE+"/"},"isbn":"9781041091981","numberOfPages":248,
  "datePublished":"2026-11-20","publisher":{"@type":"Organization","name":"David Fulton (Routledge)"},
  "image":SITE+"/assets/share.jpg","url":SITE+"/book.html","sameAs":BUY}
import json, re as _re
def smarten(h):
    # curly apostrophes in visible text only, leaving tags, scripts and styles alone
    parts = _re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', h, flags=_re.S)
    return "".join(p if p.startswith("<") else p.replace("'", "’") for p in parts)

def page(fname, title, desc, body, data=None):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    social = "".join(f'<a href="{u}">{n}</a>' for n, u in SOCIAL)
    ask = "" if fname == "contact.html" else '''<div class="wrap"><div class="ask">
<div><h2>Planning an INSET day or a conference?</h2><p>I take on a small number of talks and INSET days each year, all on belonging.</p></div>
<a class="btn yellow" href="contact.html">Get in touch</a>
</div></div>'''
    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="canonical" href="{SITE}/{"" if fname=="index.html" else fname}">
<meta property="og:url" content="{SITE}/{"" if fname=="index.html" else fname}">
<meta property="og:image" content="{SITE}/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Building Belonging in Schools by Jon Hutchinson">
<meta property="og:site_name" content="Jon Hutchinson">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@jon_hutchinson_">
<meta name="theme-color" content="#005E43">
<link rel="icon" href="{FAVICON}">{"".join(f'<script type="application/ld+json">{json.dumps(d)}</script>' for d in (data or []))}
<link rel="preload" href="fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<aside class="announce" aria-label="New book"><div class="wrap"><span>{ANNOUNCE}</span><a href="{BUY}">{BUY_LABEL}</a></div></aside>
<header class="top"><div class="wrap">
<a class="name" href="index.html">Jon Hutchinson</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot">{ask}
<div class="wrap"><div class="base"><span>© 2026 Jon Hutchinson</span><nav aria-label="Social">{social}</nav></div></div>
</footer>
<script>
(function(){{var b=document.querySelector('.menu'),n=document.getElementById('nav');
b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Close':'Menu';}});}})();
</script>
</body>
</html>
'''
    html = smarten(html)
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)

# Early praise, taken from Jon's launch graphics.
def p(cls, quote, name, role):
    return f'<figure class="p {cls}"><blockquote>{quote}</blockquote><figcaption><b>{name}</b>{role}</figcaption></figure>'
PRAISE = [
 p("w w4 big-q", "“Very few books shift a national conversation. Building Belonging in Schools is one of them.”", "Mary Myatt", "Education writer and speaker, founder of The Myatt &amp; Co Curriculum"),
 p("y w2", "<b>Some books confirm what you already think.</b> This one doesn’t.", "Ben Erskine", "Executive Principal at The 4 Cs Academy Trust"),
 p("g", "“Genuinely one of the best books I have ever read. Possibly the perfect edu-book.”", "Peps McCrea", "Director of Education, Steplab"),
 p("dk", "“It dismantles the false choice between belonging and academic rigour.”", "Dr Haili Hughes", "Associate Professor of Educational Impact and Innovation at La Trobe University, Melbourne"),
 p("g w2", "<b>“This book will</b> change lives.”", "Rachel Higginson", "Speaker and education thinker, founder of Finding My Voice, Director of The Huish Centre"),
 p("s w4", "“Amongst the host of teachers and education leaders writing about ‘belonging’, Jon emerges as the most authentic and expert voice.”", "Adam Boxer", "Science Teacher and Education Director of Carousel"),
 p("w", "<b>“No trendy platitudes here.”</b> “...a critical, forensic discussion of what belonging actually is, and how it is built in schools.”", "Sam Crome", "Primary Headteacher and Director of Education at Xavier CET"),
 p("y", "“Brilliantly combining research, practical wisdom and moral purpose.”", "Siobhan Meredith", "Executive Director of Education at the Ted Wragg Trust"),
 p("s", "“Building Belonging in Schools comes at a key moment for our sector, and this book is full of perspective, reality and clear focus.”", "Adam Dabin", "CEO at Horizons Education Trust"),
 p("dk", "“Building Belonging in Schools will become an invaluable and seminal text on the subject.”", "Chris Darvill", "Deputy Headteacher at Teignmouth Community School"),
]

SERIES = [("Why Belonging?", "why-belonging", "April 2026"),
          ("The Origins of Belonging", "the-origins-of-belonging", "May 2026"),
          ("You can't do belonging", "you-cant-do-belonging", "May 2026"),
          ("Five misconceptions about belonging", "five-misconceptions-about-belonging", "June 2026")]
def series():
    return '<ol class="series">' + "".join(
        f'<li><a href="{SUBSTACK}/p/{s}"><span class="n">{i}</span><span class="t">{t}</span><span class="m">{d}</span></a></li>'
        for i, (t, s, d) in enumerate(SERIES, 1)) + '</ol>'

PARTS = '''<ol class="series">
<li><div class="row"><span class="n">1</span><span class="t">The science of belonging<small>What psychology and neurobiology tell us about belonging, and how it connects to learning.</small></span></div></li>
<li><div class="row"><span class="n">2</span><span class="t">Primary school<small>Starting school, play, shared values and rituals, and children seeing themselves at school.</small></span></div></li>
<li><div class="row"><span class="n">3</span><span class="t">Transition to secondary<small>Why belonging is at its most fragile in the move to secondary, and what schools can do about it.</small></span></div></li>
<li><div class="row"><span class="n">4</span><span class="t">Secondary school<small>The adolescent brain, relationships between pupils and teachers, and peer pressure.</small></span></div></li>
</ol>'''


HLI_URL = "https://www.bloomsbury.com/uk/series/how-to-lead-it/"
HLI_BOOKS = [("english", "Primary English", "Tricia Moss and Sallie Stanton", "english-9781801996501"), ("maths", "Primary Maths", "Shannen Doherty", "maths-9781801994712"),
             ("science", "Primary Science", "Kirsty Simkin", "science-9781801996266"), ("history", "Primary History", "Alex Pethick", "history-9781801996914"),
             ("geography", "Primary Geography", "Emma Lennard", "geography-9781801996242"), ("re", "Primary RE", "Katie Gooch", "re-9781801998789"),
             ("art", "Primary Art &amp; Design", "Naomi Pilling", "art-and-design-9781801998321")]
def hli():
    covers = "".join(f'<li><a href="https://www.bloomsbury.com/uk/how-to-lead-it-primary-{u}/"><img src="assets/hli-{k}.jpg" width="400" height="611" loading="lazy" alt="Cover of How to Lead It: {t}, by {a}"><b>{t}</b><span>{a}</span></a></li>' for k, t, a, u in HLI_BOOKS)
    return f'''<section class="sky pad" id="how-to-lead-it"><div class="wrap stack-l">
<div class="split">
<h2>How to Lead It</h2>
<div class="stack"><p>I'm the series editor of <i>How to Lead It</i>, a set of books from Bloomsbury for primary subject leaders. Each one is written by someone who really knows the subject. They cover the research, what a good curriculum looks like, and how to lead it across a school, with classroom examples and case studies along the way.</p>
<div class="btns"><a class="btn solid" href="{HLI_URL}">See the series at Bloomsbury</a></div></div>
</div>
<ul class="covers">{covers}</ul>
</div></section>'''

os.makedirs(OUT, exist_ok=True)

# ---- Home -----------------------------------------------------------------
home = f'''<section class="field green hero">
{circles("width:15vw;background:var(--blue);right:-4vw;top:-6vw", "width:5vw;background:var(--sky);right:9vw;top:5vw", "width:11vw;background:var(--sky);left:-6vw;bottom:8%")}
<div class="wrap pad-s"><div class="hero-grid">
<div class="hero-copy">
<h1>“What if nobody likes me?”</h1>
<p class="big">My daughter whispered that at the school gate on her first day of Reception. It was a very big question from a very small person, and most children are asking some version of it. <b>My new book is about how schools can answer it.</b></p>
<div class="btns"><a class="btn yellow" href="{BUY}">{BUY_LABEL}</a><a class="btn ghost" href="speaking.html">Book a talk</a></div>
</div>
{ART}
</div></div></section>

<section class="pad"><div class="wrap intro">
<img class="photo off-y" src="assets/reading.jpg" width="800" height="624" alt="Jon reading a picture book with his young daughter, who is cuddling a soft toy.">
<div class="stack-l" style="gap:32px">
<p class="big">I'm Jon Hutchinson. I was a primary teacher and assistant head, I helped to set up Oak National Academy, and I've spent most of my career arguing for a demanding, knowledge-rich curriculum. I still believe in all of that. I now write and speak about belonging, because it's one of the things that lets every pupil get there.</p>
<p class="note"><a href="about.html">More about me</a></p>
</div>
</div></section>

<section class="pad" style="padding-top:0"><div class="wrap stack-l">
<h2>What early readers say about the book</h2>
<div class="wall">{"".join(PRAISE[:6])}</div>
<div class="btns"><a class="btn solid" href="book.html">About the book</a><a class="btn" href="{BUY}">{BUY_LABEL}</a></div>
</div></section>

<section class="yellow pad"><div class="wrap intro" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr)">
<div class="stack-l" style="gap:28px">
<h2>Keynotes and INSET days, all on belonging.</h2>
<p class="big" style="font-size:clamp(21px,2vw,26px)">I speak at conferences and trust events, and I run INSET days for whole staff teams. Every session starts with the science, because belonging gets treated as a bit fluffy and it really isn't.</p>
<div class="btns"><a class="btn solid" href="speaking.html">Talks and INSET days</a></div>
</div>
<img class="photo off-g" loading="lazy" src="assets/talk.jpg" width="1500" height="1012" alt="Jon on stage talking to a full room about the Building Belonging Project.">
</div></section>

<section class="pad"><div class="wrap stack-l">
<div class="split">
<h2>The belonging series</h2>
<div class="stack"><p>I've been writing a series on the science of belonging on Substack. It's best read in order.</p>
<div class="btns"><a class="btn" href="{SUBSTACK}/subscribe">Get new posts by email</a></div></div>
</div>
{series()}
<p class="note"><a href="writing.html">All writing</a></p>
</div></section>

{hli()}'''
page("index.html", "Jon Hutchinson | Building Belonging in Schools",
     "Jon Hutchinson is an education writer and speaker, and the author of Building Belonging in Schools. Keynotes and INSET days on belonging.", home, [PERSON])

# ---- Book -----------------------------------------------------------------
book = f'''<section class="field green hero">
{circles("width:15vw;background:var(--blue);right:-4vw;top:-6vw", "width:11vw;background:var(--sky);left:-6vw;bottom:8%")}
<div class="wrap pad-s"><div class="hero-grid">
<div class="hero-copy">
<h1 style="font-size:clamp(46px,7.4vw,112px)">Building Belonging in Schools</h1>
<p class="big"><i>Cultivating Classrooms of Connection.</i> Schools in England spent a decade getting serious about curriculum, and children have benefited. But a curriculum only works if children feel they belong in the room where it's taught. <b>This book sets out what the research says about belonging and what schools can do with it.</b></p>
<div class="btns"><a class="btn yellow" href="{BUY}">{BUY_LABEL}</a><a class="btn ghost" href="contact.html">Copies for your staff</a></div>
</div>
{ART}
</div></div></section>

<section class="pad"><div class="wrap stack-l">
<div class="split">
<h2>From the first day of Reception to the end of secondary</h2>
<div class="stack">
<p>The book starts with the science: what psychologists and neuroscientists have found out about our need to belong, and why it matters so much for learning. Then it follows children through school, from the Reception gate to the move to secondary and on through adolescence.</p>
<p>It's a practical book. It's written for people who work in schools, and I've tried to keep it grounded in what a normal school week looks like.</p>
</div></div>
{PARTS}
</div></section>

<section class="pad" style="padding-top:0"><div class="wrap stack-l">
<h2>Early praise</h2>
<div class="wall">{"".join(PRAISE)}</div>
</div></section>

<section class="sky pad"><div class="wrap split even">
<div class="stack"><h2>Reading it with your staff</h2>
<p>If you'd like copies for a whole staff team or a leadership group, get in touch and I'll point you to the best way to order for your school or trust. I also run INSET days built around the book.</p>
<div class="btns"><a class="btn solid" href="contact.html">Ask about copies</a><a class="btn" href="speaking.html">INSET days</a></div></div>
<ul class="rows">
<li>Publisher<span>David Fulton, an imprint of Routledge</span></li>
<li>Series<span>The Teacher CPD Academy, edited by Bradley Busch and Edward Watson of InnerDrive</span></li>
<li>Length<span>248 pages</span></li>
<li>For<span>Teachers and leaders in primary and secondary schools</span></li>
</ul>
</div></section>'''
page("book.html", "Building Belonging in Schools | Jon Hutchinson",
     "Building Belonging in Schools: Cultivating Classrooms of Connection, by Jon Hutchinson. What the research says about belonging and what schools can do with it.", book, [BOOK])

# ---- Speaking -------------------------------------------------------------
speaking = f'''<section class="field yellow head">
{circles("width:24vw;background:var(--green);right:-8vw;bottom:-11vw", "width:7vw;background:var(--blue);right:13vw;top:-3vw")}
<div class="wrap">
<h1>Keynotes and INSET days on belonging</h1>
<p class="big">From 2027 I'm taking on a small number of talks and INSET days each year. They're all on belonging, and they're all built on the research in the book.</p>
<div class="btns"><a class="btn solid" href="contact.html">Enquire about a date</a></div>
</div></section>

<section class="pad"><div class="wrap stack-l"><img class="photo off-y" src="assets/talk.jpg" width="1500" height="1012" alt="Jon on stage talking to a full room about the Building Belonging Project."><div class="formats">
<div><p class="note">Keynote</p><h2 style="font-size:clamp(30px,3.4vw,46px)">Building belonging in schools</h2>
<p>For conferences and trust events. I set out what the research says about belonging, why it matters for learning, and what it asks of schools. It suits a mixed audience of teachers and leaders.</p></div>
<div><p class="note">INSET day</p><h2 style="font-size:clamp(30px,3.4vw,46px)">Belonging for your whole staff</h2>
<p>Whole-staff training built around the book. I plan it with your senior team beforehand so it fits your school, and staff leave with things they can try in their own classrooms.</p></div>
</div></div></section>

<section class="field green">
{circles("width:12vw;background:var(--sky);right:-5vw;top:-5vw")}
<div class="wrap pad stack-l">
<div class="split">
<h2>The same ground as the book, shaped for your phase</h2>
<div class="stack">
<p>Every session starts with the science, because belonging gets treated as a bit fluffy and it really isn't. From there I focus on the part of school that matters to the people in the room, whether that's primary, the move to secondary, or secondary.</p>
<p>I spent years working on curriculum and teacher development, and I still care about high standards. The argument I make is that belonging is one of the things that lets pupils meet them.</p>
</div></div>
{PARTS}
</div></section>

<section class="pad"><div class="wrap stack-l">
<h2>How booking works</h2>
<ol class="steps">
<li><h3>Tell me about your event</h3><p>The date, who will be in the room, and what you'd like staff to take away.</p></li>
<li><h3>We plan it together</h3><p>A short call with you or your senior team to agree the focus.</p></li>
<li><h3>I shape the session</h3><p>The content is tailored to your phase and to where your school is with this work.</p></li>
</ol>
<p class="note grey measure">I've spoken at events including the Festival of Education, researchED and the Steplab conference, and worked with dozens of trusts and schools across the country and internationally.</p>
</div></section>'''
page("speaking.html", "Speaking | Jon Hutchinson",
     "Keynotes and INSET days on belonging in schools from Jon Hutchinson, author of Building Belonging in Schools.", speaking)

# ---- Writing --------------------------------------------------------------
def posts(items):
    return '<ul class="series posts">' + "".join(
        f'<li><a href="{u}"><span class="t">{t}</span><span class="m">{m}</span></a></li>' for t, u, m in items) + '</ul>'
writing = f'''<section class="field sky head">
{circles("width:22vw;background:var(--blue);right:-7vw;top:-9vw")}
<div class="wrap">
<h1>Writing</h1>
<p class="big">I write on Substack, at the moment mostly a series on the science of belonging. New posts go out by email.</p>
<div class="btns"><a class="btn solid" href="{SUBSTACK}/subscribe">Get new posts by email</a></div>
</div></section>

<section class="pad"><div class="wrap stack-l">
<div class="split"><h2>The belonging series</h2><p>Four posts so far, with more to come. It's best read in order, so start with <i>Why Belonging?</i></p></div>
{series()}
</div></section>

<section class="paper pad"><div class="wrap stack-l">
<div class="split"><h2>On curriculum and assessment</h2><p>The work I'm probably still best known for.</p></div>
{posts([("The three best arguments against a knowledge-rich curriculum (and why I think they're wrong)", SUBSTACK + "/p/the-three-best-arguments-against", "Substack, November 2026"),
        ("There's no magic widget", SUBSTACK + "/p/theres-no-magic-widget", "Substack, November 2026"),
        ("The forgotten third: something must be done", SUBSTACK + "/p/the-forgotten-third-something-must", "Substack, August 2026"),
        ("The sweet spot for teacher autonomy and the war against fidelity", "https://www.tes.com/magazine/teaching-learning/general/sweet-spot-teacher-autonomy-and-war-against-fidelity", "Tes"),
        ("Would you sacrifice a GCSE grade for a more holistic education?", "https://www.tes.com/magazine/analysis/general/gcse-grade-holistic-education", "Tes"),
        ("6 ideas for taking a curriculum deep dive", "https://www.teachwire.net/news/6-ideas-for-taking-a-curriculum-deep-dive-with-resources/", "Teach Primary"),
        ("The Early Career Framework reforms: something to get excited about", "https://teaching.blog.gov.uk/2021/03/30/the-early-career-framework-reforms-something-to-get-excited-about/", "Department for Education")])}
</div></section>

{hli()}

<section class="pad"><div class="wrap split">
<h2>Other books</h2>
<ul class="rows">
<li><a href="book.html">Building Belonging in Schools</a><span>David Fulton, 2026</span></li>
<li>The researchED Guide to Leadership<span>Chapter</span></li>
<li>Primary Huh 2<span>Chapter</span></li>
</ul>
</div></section>'''
page("writing.html", "Writing | Jon Hutchinson",
     "Jon Hutchinson's writing on belonging, curriculum and teaching, including his Substack series on the science of belonging.", writing)

# ---- About ----------------------------------------------------------------
about = '''<section class="head"><div class="wrap">
<h1>A curriculum person who ended up writing about belonging</h1>
</div></section>

<section class="paper pad"><div class="wrap split">
<div class="prose">
<p>I started as a primary teacher at Reach Academy Feltham, an all-through school in west London, and became assistant head there. While I was teaching I was also a Visiting Fellow at Ambition Institute, tutoring on the Masters in Expert Teaching.</p>
<p>From 2018 to 2020 I led the development of a fully resourced humanities curriculum for Key Stage 2, which won funding from the Department for Education's Curriculum Fund and went on to be taught in more than 150 schools. During the pandemic I was part of the team that set up Oak National Academy, and I led its primary humanities curriculum for the first year.</p>
<p>I've advised the Department for Education on and off for about a decade. I was a member of the group that developed the Early Career Framework, and I sat on the government's independent Curriculum and Assessment Review panel. Since 2022 I've held a fellowship with New America on the Learning Sciences Exchange.</p>
<p>With my brother I co-founded Meno Academy, which gives primary teachers the subject knowledge behind what they teach. I'm also the series editor of <a href="writing.html#how-to-lead-it"><i>How to Lead It</i></a>, a set of books for primary subject leaders published by Bloomsbury.</p>
<h2>Why belonging</h2>
<p>I spent years arguing for a knowledge-rich curriculum and explicit teaching, and I haven't changed my mind about any of that. I care about high standards. My work on belonging starts from a simple question: what does it take for every pupil to meet them?</p>
<p>The research on that question is a lot more rigorous than people assume, and <a href="book.html"><i>Building Belonging in Schools</i></a> is my attempt to set it out for teachers and leaders.</p>
<p class="note grey">Some of my earlier work was published under the name Jon Brunskill.</p>
</div>
<div class="stack-l"><img class="photo off-s" src="assets/stage.jpg" width="800" height="940" alt="Jon speaking on stage, holding a microphone.">
<ul class="rows">
<li><a href="book.html">Building Belonging in Schools</a><span>Book, David Fulton, 2026</span></li>
<li><a href="https://www.buildingbelonging.org">Building Belonging Project</a><span>Expert interviews and classroom resources on belonging</span></li>
<li><a href="https://www.meno.academy">Meno Academy</a><span>Subject knowledge videos for primary teachers</span></li>
<li><a href="https://www.thenational.academy">Oak National Academy</a><span>Primary humanities lead in its first year</span></li>
<li>Early Career Framework<span>Member of the group that developed it</span></li>
<li>Key Stage 2 humanities curriculum<span>Published by Pearson, taught in more than 150 schools</span></li>
</ul></div>
</div></section>'''
page("about.html", "About | Jon Hutchinson",
     "About Jon Hutchinson: former primary teacher and assistant head, author of Building Belonging in Schools, co-founder of Meno Academy.", about, [PERSON])

# ---- Contact --------------------------------------------------------------
social_rows = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOCIAL)
contact = f'''<section class="field green head">
{circles("width:20vw;background:var(--yellow);right:-6vw;bottom:-9vw", "width:6vw;background:var(--sky);right:16vw;top:-2vw")}
<div class="wrap">
<h1>Get in touch</h1>
<p class="big" style="color:var(--sky)">For talks, INSET days, copies of the book for your staff, or press and podcast requests, email me.</p>
<p class="email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>

<section class="pad"><div class="wrap split">
<div class="stack"><h2>Booking a talk or INSET day?</h2>
<p>It helps if your email includes:</p>
<ul class="rows">
<li>The date, or the dates you're choosing between</li>
<li>Where it is, and whether it's in person or online</li>
<li>Who will be in the room, and roughly how many people</li>
<li>What you'd like staff to take away</li>
</ul>
</div>
<ul class="rows">{social_rows}</ul>
</div></section>'''
if EMAIL:
    page("contact.html", "Contact | Jon Hutchinson",
         "Get in touch with Jon Hutchinson about talks and INSET days on belonging, or copies of Building Belonging in Schools.", contact)
else:
    print("SITE_EMAIL not set: contact.html not rebuilt, keep the live copy")

# ---- 404, redirects for old Google Sites addresses, sitemap ---------------
nf = f'''<section class="head"><div class="wrap">
<h1>Sorry, that page isn't here</h1>
<p class="big">It may have moved when the site was rebuilt. Try the <a href="/">home page</a>, or one of these:</p>
<div class="btns"><a class="btn solid" href="/book.html">The book</a><a class="btn" href="/speaking.html">Speaking</a><a class="btn" href="/writing.html">Writing</a><a class="btn" href="/contact.html">Contact</a></div>
</div></section>'''
page("404.html", "Page not found | Jon Hutchinson", "This page could not be found.", nf)
p404 = os.path.join(OUT, "404.html"); t = open(p404, encoding="utf-8").read()
t = t.replace('<link rel="stylesheet" href="site.css">', '<link rel="stylesheet" href="/site.css">\n<meta name="robots" content="noindex">')
t = t.replace('href="fonts/', 'href="/fonts/').replace('src="assets/', 'src="/assets/')
for h, _ in NAV: t = t.replace(f'href="{h}"', f'href="/{h}"')
t = t.replace('href="index.html"', 'href="/"')
open(p404, "w", encoding="utf-8").write(t)
# the stylesheet loads fonts relatively, which works from /site.css on any path

for old, new in [("home.html", "/"), ("projects.html", "/about.html")]:
    open(os.path.join(OUT, old), "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><title>Jon Hutchinson</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{new}">
<meta http-equiv="refresh" content="0; url={new}"></head>
<body><p><a href="{new}">This page has moved. Continue to the new page.</a></p></body></html>''')

import datetime
today = datetime.date.today().isoformat()
urls = [SITE + "/"] + [f"{SITE}/{h}" for h, _ in NAV]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

# keep the build source in the repository; Jekyll on GitHub Pages does not publish folders starting with _
src_out = os.path.join(OUT, "_source"); os.makedirs(src_out, exist_ok=True)
for f in ("build.py", "site.css", "shots.py"):
    shutil.copy(os.path.join(SRC, f), src_out)
open(os.path.join(src_out, "README.md"), "w").write("Source for jonhutchinson.com. Run `python3 build.py OUTPUT_FOLDER` with fonts/ and assets/ alongside.\n")

for d in ("fonts", "assets"):
    shutil.copytree(os.path.join(SRC, d), os.path.join(OUT, d), dirs_exist_ok=True)
shutil.copy(os.path.join(SRC, "site.css"), os.path.join(OUT, "site.css"))
print("built", OUT)
