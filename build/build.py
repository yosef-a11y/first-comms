import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIZ = 'https://first-comms.com/#business'

def page(slug, title, desc, h1, lede, crumb, body, faqs, service_name, fig, fig_alt, show_related=True):
    url = f'https://first-comms.com/{slug}/'
    faq_ld = [{"@type":"Question","name":q,
               "acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faqs]
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"WebPage","@id":url+"#webpage","url":url,"name":title,
       "description":desc,"isPartOf":{"@id":"https://first-comms.com/#website"},
       "about":{"@id":BIZ},"inLanguage":"en-US"},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":"https://first-comms.com/"},
        {"@type":"ListItem","position":2,"name":crumb,"item":url}]},
      {"@type":"Service","name":service_name,"provider":{"@id":BIZ},
       "areaServed":[{"@type":"State","name":n} for n in ("New Jersey","New York","Pennsylvania")],"url":url},
      {"@type":"FAQPage","mainEntity":faq_ld}]}

    faq_html = '\n'.join(f'''        <div class="faq-item">
          <button class="faq-q" type="button" aria-expanded="false">
            {q}
            <svg class="chev" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>
          </button>
          <div class="faq-a"><p>{a}</p></div>
        </div>''' for q, a in faqs)

    others = [s for s in SLUGS if s[0] != slug]
    related = '\n'.join(
        f'        <li><a href="/{s}/"><strong>{n}</strong><span>{b}</span></a></li>'
        for s, n, b in others)

    # The form is lifted from index.html, which hardcodes the homepage's
    # thank-you page. Point it at this page's own copy, so that even with
    # JavaScript disabled the visitor lands somewhere real.
    form_html = shell.FORM.replace(
        'value="https://first-comms.com/thank-you.html"',
        f'value="https://first-comms.com/{slug}/thank-you.html"')

    # The related block is the same six links on every page. On the area pages that
    # made the only identical text they shared (measured at 100% of 56 words), so
    # they rely on the footer for those links instead.
    related_html = f'''<section class="section bg-card">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Also on this site</span>
        <h2>Related</h2>
      </div>
      <ul class="related">
{related}
      </ul>
    </div>
  </section>''' if show_related else ''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#240D07">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="format-detection" content="telephone=yes">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">

<meta property="og:type" content="website">
<meta property="og:site_name" content="FirstComms">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://first-comms.com/images/og-image.png">
<meta name="twitter:card" content="summary_large_image">

{shell.ICON}
<link rel="stylesheet" href="/styles.css">
{shell.JSCLASS}

{shell.GTAG}

<script type="application/ld+json">
{json.dumps(ld, indent=2)}
</script>

{shell.WC}
</head>

<body>
<a class="skip" href="#lead-form">Skip to the enquiry form</a>
{shell.SPRITE}

{shell.HEADER_SUB.replace(f'href="/{slug}/"', f'href="/{slug}/" aria-current="page"')}

<main id="top">

  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-copy">
        <nav class="crumb" aria-label="Breadcrumb">
          <a href="/">FirstComms</a> <span aria-hidden="true">&rsaquo;</span> <span>{crumb}</span>
        </nav>
        <h1 id="hero-headline">{h1}</h1>
        <p class="hero-sub">{lede}</p>

        <!-- Absolute /images/ path on purpose: url() in an inline style resolves
             against the document, so a relative one would look inside this
             page's own directory. Two files so a phone never pulls the desktop
             crop. -->
        <div class="hero-figure" role="img" aria-label="{fig_alt}"
             style="--fig-sm:url('/images/{fig}-sm.jpg');--fig-lg:url('/images/{fig}.jpg')"></div>

        <ul class="hero-points">
          <li><svg width="17" height="17" viewBox="0 0 24 24"><use href="#i-check"/></svg>
            <span><strong>Testing</strong> that tells you whether you even need a system</span></li>
          <li><svg width="17" height="17" viewBox="0 0 24 24"><use href="#i-check"/></svg>
            <span><strong>Design and installation</strong> by our own crew</span></li>
          <li><svg width="17" height="17" viewBox="0 0 24 24"><use href="#i-check"/></svg>
            <span><strong>Yearly testing</strong> after, so you stay compliant</span></li>
        </ul>

        <div class="badge-row" aria-label="Standards we build to">
          <span class="badge">IFC 510</span>
          <span class="badge">NFPA 1225</span>
          <span class="badge">NFPA 72</span>
          <span class="badge">UL 2524</span>
          <span class="badge">500+ Systems Installed</span>
          <span class="badge">14+ Years</span>
        </div>

      </div>

{form_html}
    </div>
  </section>

{body}

  <section class="cta-band">
    <div class="container cta-inner">
      <div>
        <p class="cta-h">Tell us about the building.</p>
        <p>We&rsquo;ll tell you what&rsquo;s required and what it costs to find out. No obligation.</p>
      </div>
      <div class="cta-actions">
        <a class="btn" href="#lead-form">Ask about your building</a>
        <a class="btn btn-line phone-link" href="tel:+17323028992">732-302-8992</a>
      </div>
    </div>
  </section>

  <section class="section" id="faq">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Questions</span>
        <h2>What people ask us about this</h2>
      </div>
      <div class="faq" id="faqList">
{faq_html}
      </div>
    </div>
  </section>
{related_html}

</main>

{shell.FOOTER_SUB}

{shell.CALLBAR}

{shell.TAIL}
</body>
</html>
'''

# ---------------------------------------------------------------- local pages
def local_body(stock_lede, stock_cards, code_lede, first_checks):
    """Area pages. The building-stock section and the first-checks list are written
    per town and carry the weight. The code paragraph is deliberately short and
    links to the requirements page instead of restating it: the law is the same
    statewide, so repeating it on every area page would only manufacture four
    near-identical pages. No claims about work done in any particular town."""
    return (
      sec('stock','Why buildings here fail','What the local building stock does to a radio signal',
          stock_lede, cards(stock_cards))
      + sec('code','Who decides','The code is statewide. The interpretation is not.',
            code_lede, '', cls='section bg-card')
      + sec('checks','Where we look first','What a survey here usually turns up',
            'Every building is measured rather than assumed, but the stock around here fails in '
            'recognisable places. These are the areas a survey tends to find first.',
            steps(first_checks), cls='section bg-dark')
    )

SLUGS = [
 ('errc-systems','ERRCS installation','What the code asks for, and how a building proves it'),
 ('bda-systems','BDA system installation','The equipment itself — what goes in and what it costs to run'),
 ('rf-testing','ERRCS &amp; radio coverage testing','How a building is measured, and what the report says'),
 ('errcs-inspection-repair','ERRCS inspection &amp; repair','Annual testing, failed inspections and systems that have stopped working'),
 ('public-safety-das','Public safety DAS','The antenna network that carries the signal through the building'),
 ('errcs-requirements','ERRCS requirements','The benchmarks a building is actually measured against'),
]

def sec(id_, eyebrow, h2, lede, inner, cls='section'):
    return f'''  <section class="{cls}" id="{id_}">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{h2}</h2>
        <p class="lede">{lede}</p>
      </div>
{inner}
    </div>
  </section>
'''

def cards(items):
    out = []
    for i, (t, p) in enumerate(items, 1):
        out.append(f'''        <div class="card reveal">
          <h3>{t}</h3>
          <p>{p}</p>
        </div>''')
    return '      <div class="grid-3">\n' + '\n'.join(out) + '\n      </div>'

def steps(items):
    out = []
    for i, (t, p) in enumerate(items, 1):
        out.append(f'''        <div class="step reveal"><b>{i:02d}</b><h3>{t}</h3>
          <p>{p}</p></div>''')
    return '      <div class="steps">\n' + '\n'.join(out) + '\n      </div>'

# ---------------------------------------------------------------- ERRC
errc_body = (
 sec('what','The short version','An ERRCS is how a building passes the radio test',
   'ERRCS stands for Emergency Responder Radio Communication System &mdash; also written ERRC, for Emergency '
   'Responder Radio Coverage. It is the requirement, and the equipment installed to meet it. If firefighters cannot '
   'talk on their handheld radios inside your building, the building does not comply — and an ERRCS is what fixes that.',
   cards([
     ('Why buildings fail','Concrete, steel, low-emissivity glass and anything below grade absorb radio signal. '
      'Modern energy-efficient construction is particularly good at it, which is why new buildings fail as often as old ones.'),
     ('What gets installed','A donor antenna on the roof, an amplifier, and antennas distributed through the building. '
      'The same ERRCS installation is also called an ERCES, a <a href="/bda-systems/">BDA system</a> or a <a href="/public-safety-das/">public safety DAS</a>.'),
     ('Who decides','Your local fire official. Codes set the benchmark, but the authority that signs off on your '
      'building is the one whose interpretation counts.'),
   ]))
 + sec('code','What the code asks for','The four standards that come up',
   'Which apply depends on your jurisdiction and when the building was permitted. These are the ones that '
   'appear on nearly every project across New Jersey, New York and Pennsylvania.', cards([
     ('IFC Section 510','The in-building radio coverage requirement itself: adequate coverage for emergency responders, '
      'and the testing to demonstrate it.'),
     ('NFPA 1225','Sets the coverage benchmark — signal strength and intelligibility — and the annual testing obligation. '
      'It absorbed the older NFPA 1221.'),
     ('NFPA 72','Covers supervision and monitoring: the system has to report its own faults rather than fail quietly.'),
     ('UL 2524','The product standard for the amplifier and enclosure. Equipment that is not listed to it will not be accepted.'),
     ('Annual testing','Required every year, and it is the building owner&rsquo;s obligation, not the installer&rsquo;s. '
      'Records have to be available to the fire official.'),
     ('12-hour backup','Systems are generally required to run on battery through a power loss, in a monitored enclosure.'),
   ]), cls='section bg-card')
 + sec('prove','How compliance is proven','Four steps from flagged to signed off',
   'Nothing here is guesswork. Each step produces a document the fire official can look at.',
   steps([
     ('Test the building as it stands','A <a href="/rf-testing/">grid test</a> measures signal in every part of the building. '
      'The result is a written report, and some buildings pass without any equipment at all.'),
     ('Design to what the test found','If it fails, the test data says where and by how much. The design follows from that '
      '— not from a template, and not from a guess about the building.'),
     ('Install and commission','Our own crew installs the ERRCS. Commissioning proves the installed system actually delivers the '
      'coverage the design promised.'),
     ('Certify, then test yearly','Final acceptance testing produces the certification. After that it is an annual test, '
      'battery checks and records kept current.'),
   ]), cls='section bg-dark')
)

# ---------------------------------------------------------------- BDA
bda_body = (
 sec('what','The equipment','A BDA is an amplifier, plus everything that makes it legal',
   'BDA stands for bi-directional amplifier. On its own it is one box on a wall. A system that passes inspection is '
   'that box plus the antenna that feeds it, the cabling that distributes it, the battery that keeps it alive and the '
   'panel that reports when something is wrong.',
   cards([
     ('Donor antenna','On the roof, aimed at the public safety tower. It picks up the signal the building is blocking. '
      'Aiming it is survey work, not guesswork — the wrong heading undoes everything downstream.'),
     ('The amplifier','The BDA itself, in a NEMA-rated enclosure. It boosts the signal in both directions: tower to handheld, '
      'and handheld back out to the tower.'),
     ('Distributed antennas','Coax and antennas &mdash; the <a href="/public-safety-das/">public safety DAS</a> &mdash; carrying the signal to every floor, stairwell, elevator lobby and basement. '
      'This is most of the labour on a job.'),
     ('Battery backup','Generally 12 hours of standby, in a monitored enclosure, so the system survives the power loss '
      'that often accompanies the emergency.'),
     ('Annunciator panel','Usually in the fire command centre. It reports antenna failure, amplifier failure, low battery — '
      'so a dead system announces itself instead of being discovered during a fire.'),
     ('UL 2524 listing','The product standard for this equipment. Unlisted hardware fails inspection regardless of how well it performs.'),
   ]))
 + sec('class','Choosing equipment','Class A or Class B, and why it matters to you',
   'The distinction is the one specification question worth understanding before you buy, because it decides whether '
   'your system can be fixed when the radio landscape changes around it.', cards([
     ('Class A — channelised','Amplifies only the specific channels your responders use. Cleaner, far less likely to '
      'interfere with the public safety network, and easier to get approved. Costs more.'),
     ('Class B — broadband','Amplifies the whole band. Cheaper, quicker to configure, but it amplifies everything in the '
      'band including noise, and some jurisdictions will not accept it.'),
     ('What we do','We size it to the building and to what the local system actually uses. A Class B on a site that '
      'needed Class A is the kind of saving that gets paid back at the inspection.'),
   ]), cls='section bg-card')
 + sec('install','Installation','What the work actually looks like on site',
   'Mostly it is cabling. The schedule is driven by access to risers, stairwells and occupied floors far more than '
   'by the equipment itself.', steps([
     ('Survey and test','Before anything is specified, the building is measured. This tells us how much gain is needed '
      'and where the antennas have to go.'),
     ('Design and submittal','Drawings, equipment schedule and the cut sheets your fire official will want to see. '
      'Permitting is part of the job: we take it through to fire department sign-off, so you are not left managing it.'),
     ('Rough-in and install','Our own crew — not subcontractors. Coax, antennas, the amplifier, the battery enclosure '
      'and the annunciator, co-ordinated around whoever else is in the building.'),
     ('Commission and certify','The installed system is tested against the same grid as the original survey. '
      'That comparison is the proof it works.'),
   ]), cls='section bg-dark')
)

# ---------------------------------------------------------------- RF testing
rf_body = (
 sec('what','What a test is','A measurement, not an opinion',
   'A radio coverage test measures whether a handheld radio works everywhere inside your building. It is done against '
   'a grid, with calibrated equipment, and it produces a document. The point is that nobody has to take anyone&rsquo;s '
   'word for it — including ours.',
   cards([
     ('Signal strength','Measured in dBm. There is a floor below which a radio simply will not hold a usable connection, '
      'inbound from the tower and outbound back to it. Both directions are tested.'),
     ('Intelligibility','Signal alone is not enough — the audio has to be understandable under stress. '
      'This is scored, and a building can have signal and still fail here.'),
     ('The grid','The floor plan is divided into roughly equal areas and each one is measured. Coverage is a percentage '
      'of areas passed, not an average, so one dead stairwell cannot be hidden by a strong lobby.'),
   ]))
 + sec('areas','Where it matters most','Critical areas are held to a higher bar',
   'Most of a building is judged on general coverage. A short list of places is judged more strictly, because they are '
   'where responders work when things go wrong.', cards([
     ('General areas','The bulk of the building — offices, corridors, tenant space. Judged on overall coverage across the grid.'),
     ('Critical areas','Fire command centre, exit stairs, elevators and lobbies, pump and generator rooms, '
      'and areas below grade. Held to a higher percentage.'),
     ('The places that fail','Basements, parking structures, concrete cores, lift shafts and anything surrounded by '
      'earth or steel. If a building fails, it usually fails here first.'),
   ]), cls='section bg-card')
 + sec('report','What you get','A report you can hand to the fire official',
   'The deliverable is a document, not a phone call. It states what was measured, where, and whether it passes.',
   steps([
     ('Grid results','Every measured area with its readings, so a fail can be located rather than argued about.'),
     ('Pass or fail, stated plainly','Against the benchmark your jurisdiction applies. If the building passes, '
      'that is the end of it — there is nothing to install and nothing to buy.'),
     ('If it fails, what it would take','The same data that shows the failure shows the fix: how much gain, '
      'and roughly where the antennas need to go. That becomes the <a href="/bda-systems/">system design</a>.'),
     ('Timing advice','Test before the inspection is booked, not the week of it. A failed test discovered late is the '
      'expensive version of this problem.'),
   ]), cls='section bg-dark')
)

# ---------------------------------------------------------------- Inspection & repair
repair_body = (
 sec('what','Already have a system','Annual ERRCS inspection, and what to do when one fails',
   'Once an ERRCS or BDA system is in, it has to keep working &mdash; and keep proving it works. That means a test every '
   'year, batteries that hold their charge, and records the fire official can ask for at any time.',
   cards([
     ('Annual testing','Required every year once a system is installed, and it is the building owner&rsquo;s obligation, '
      'not the installer&rsquo;s. We do the yearly test and keep the records ready for the fire official.'),
     ('Battery checks','Systems are generally required to run on battery through a power loss. Batteries age; '
      'we check them at the yearly test and replace them when they are due.'),
     ('Fault alarms','The annunciator panel reports antenna failure, amplifier failure and low battery. If yours is '
      'showing a fault, the system is telling you it may not work when it is needed.'),
   ]))
 + sec('failed','Failed inspection','If the building or the system did not pass',
   'A fail is a measurement, not a verdict. The same grid data that shows where the building fell short shows what it '
   'would take to fix it.', cards([
     ('Retest to find the fault','We measure the building against the grid so the fail can be located &mdash; a dead '
      'stairwell, a basement, a floor &mdash; rather than argued about.'),
     ('Repair or re-tune','A failing antenna, amplifier or battery is replaced; a channelised system whose county channels '
      'have changed may need re-tuning rather than new equipment.'),
     ('Retest and document','The repaired system is tested against the same grid, and you get a written result you can '
      'hand back to the fire official.'),
   ]), cls='section bg-card')
 + sec('how','How it works','From flagged to back in compliance',
   'Each step produces something the fire official can look at.', steps([
     ('Tell us what happened','A failed inspection, a fault on the panel, or a <a href="/rf-testing/">yearly test</a> that is coming due.'),
     ('Test the building','A grid test shows what the system is actually delivering, area by area.'),
     ('Fix what the test found','Replace or re-tune whatever has stopped doing its job.'),
     ('Retest and keep the records','A documented result now, and the yearly test after that.'),
   ]), cls='section bg-dark')
)

# ---------------------------------------------------------------- public safety DAS
das_body = (
 sec('what','The short version','A DAS is the antennas. The <a href="/bda-systems/">BDA</a> is the amplifier.',
   'Distributed Antenna System is a description, not a brand: a network of antennas and cable spread '
   'through a building so a radio signal reaches every part of it. People say &ldquo;emergency DAS system&rdquo; '
   'and &ldquo;public safety DAS&rdquo; to mean the whole installation, but strictly the DAS is the distribution '
   'half &mdash; and it is the half that decides whether your building passes.',
   cards([
     ('The donor antenna','On the roof, pointed at the public safety tower. It collects the signal the '
      'building is blocking. Everything downstream depends on getting this one right.'),
     ('The amplifier','The BDA, in its enclosure. It makes the signal strong enough to be worth '
      'distributing. On its own it covers the room it is mounted in and nothing else.'),
     ('The DAS','Coaxial cable, splitters, couplers and the antennas themselves, running through risers '
      'and ceilings to every floor, stairwell, lobby and basement. This is most of the material and most '
      'of the labour on any job.'),
   ]))
 + sec('cellular','One word, two different systems','A public safety DAS is not the DAS that fixes cell service',
   'Both are called a DAS, which causes a lot of confusion on job sites and in specifications. They are '
   'different systems on different frequencies answering to different rules, and one does not do the other&rsquo;s job.',
   cards([
     ('Public safety DAS','Carries the fire and police radio bands. Required by fire code where coverage '
      'fails, inspected by the fire official, and tied to a certificate of occupancy. This is what we install.'),
     ('Cellular DAS','Carries the carrier bands so phones work indoors. An amenity, not a code requirement, '
      'and no fire official signs off on it. A building can have one and still fail its radio test.'),
     ('Why it matters to you','If a contractor quotes &ldquo;a DAS&rdquo; without saying which, ask. Buying the '
      'wrong one is an expensive way to still be non-compliant on inspection day.'),
   ]), cls='section bg-card')
 + sec('design','Laying it out','Where the antennas go, and why it is never a formula',
   'Antenna count comes from measurement, not from floor area. Two buildings of the same size can need '
   'very different systems depending on what they are built from and how the signal already behaves inside them.',
   steps([
     ('Measure first','The grid test shows where coverage already works and where it dies. Those readings '
      'are the design brief &mdash; everything else is guesswork dressed up as a quote.'),
     ('Follow the construction','Concrete cores, below-grade levels, lift shafts and stairwells are where '
      'signal disappears, and they are also where responders need it most. They drive antenna placement far '
      'more than square footage does.'),
     ('Budget the cable','Every run, splitter and coupler loses signal. A long horizontal run on a big floor '
      'plate can lose more than the amplifier gained, which is why cable routing is designed rather than improvised.'),
     ('Build it to survive','Codes commonly require the distribution to keep working during a fire for a set '
      'period, which means fire-rated cable or equivalent protection in the areas that matter. Your fire '
      'official sets the standard that applies.'),
   ]), cls='section bg-dark')
)

# ---------------------------------------------------------------- requirements
req_body = (
 sec('benchmark','The measurement','What &ldquo;adequate coverage&rdquo; actually means',
   'Codes do not say a radio should &ldquo;work well&rdquo;. They set numbers, and a building either meets them '
   'or does not. Three things are measured, and a building has to satisfy all three &mdash; strong signal with '
   'unintelligible audio still fails.',
   cards([
     ('Signal strength','Measured in dBm. Most jurisdictions set a floor around &minus;95 dBm, and it has to be '
      'met in both directions: what reaches the handheld from the tower, and what gets back out. Passing one way '
      'and failing the other is common in buildings with thick cores.'),
     ('Intelligibility','Whether the audio can actually be understood, scored rather than guessed at. NFPA 1225 '
      'uses a Delivered Audio Quality scale, with 3.0 the usual benchmark &mdash; roughly, understood with '
      'occasional repetition. A noisy but strong signal fails here.'),
     ('Both directions','Inbound and outbound are tested separately because they fail separately. A responder who '
      'can hear dispatch but cannot be heard is in a worse position than one with no signal at all, because '
      'nobody outside knows it.'),
   ]))
 + sec('coverage','How much of the building','Ninety-five per cent, and ninety-nine where it matters',
   'Coverage is scored as a share of measured areas, not as an average. That distinction is the whole point: an '
   'average lets a strong lobby hide a dead stairwell, and a percentage of areas does not.',
   cards([
     ('General areas','Typically 95% of the building has to pass &mdash; offices, corridors, tenant space, the '
      'bulk of the floor plate.'),
     ('Critical areas','Usually 99%, with no allowance for the odd failure. The list commonly covers the fire '
      'command centre, exit stairs and passageways, elevator lobbies, fire pump and generator rooms, areas of '
      'refuge and anything below grade.'),
     ('The grid','The floor plan is divided into roughly equal areas and each is measured on its own. Twenty '
      'grids per floor is a common approach. The result is a count of areas passed, which is why one bad '
      'stairwell shows up instead of averaging away.'),
   ]), cls='section bg-card')
 + sec('system','The equipment itself','What the installed system has to satisfy',
   'Separate from whether the building has coverage, the system that provides it has its own requirements. These '
   'are the ones that fail an otherwise working installation at inspection.',
   cards([
     ('UL 2524 listing','The product standard for in-building emergency radio equipment. Hardware that is not '
      'listed to it is generally not accepted, however well it performs on the day of the test.'),
     ('Supervision','Under NFPA 72 the system has to report its own faults &mdash; antenna failure, amplifier '
      'failure, loss of mains, low battery &mdash; to an annunciator, usually in the fire command centre. A system '
      'that fails silently is treated as no system.'),
     ('Standby power','Commonly twelve hours of battery, because the power often goes before the responders '
      'arrive. The batteries are consumables and are part of what the annual inspection checks.'),
     ('Enclosure and survivability','Equipment in a rated enclosure, and distribution that keeps working during a '
      'fire for a set period &mdash; rated cable, protected pathways, or both, depending where it runs.'),
     ('Licensee consent','Federal rules generally require permission from the licence holder of the frequencies '
      'before anyone rebroadcasts them. It surprises most owners. Ask early who is responsible for obtaining it '
      'on your project, because it is not always the installer.'),
     ('No interference','The system must not degrade the network it supports. This is why oscillation protection '
      'and donor antenna isolation get scrutinised, and why a channelised amplifier is often preferred.'),
   ]))
 + sec('ongoing','After it passes','Compliance is a date, not a certificate',
   'Passing once is the start. The obligation sits with the building owner from then on, not with whoever did the '
   'installation.',
   steps([
     ('Acceptance testing','The finished system is measured against the same grid used to test the empty '
      'building. That comparison is the evidence it works, and it is what produces the certification.'),
     ('Annual testing','Required every year in most jurisdictions. It is the owner&rsquo;s responsibility, and it '
      'is the step most often missed after a handover.'),
     ('Batteries and faults','Standby batteries are replaced on a cycle rather than when they fail, and any fault '
      'the annunciator has reported since the last visit gets resolved and documented.'),
     ('Records','Your fire official can ask for the current test record. Keeping it where it can be produced is '
      'part of compliance, not an afterthought.'),
   ]), cls='section bg-dark')
)

JC_BODY = local_body(
  'Jersey City has the newest high-rise stock in the state, and that is precisely the problem. Post-tension '
  'concrete, structural glass and parking decks stacked below grade are very good at keeping radio signal out, '
  'and a building finished last year is as likely to fail as one finished in 1970.',
  [('Residential towers','Concrete cores and floor slabs attenuate badly, and the stair cores that responders '
    'climb are the worst-served part of the building. Coverage usually holds in the amenity floors and dies in '
    'the stairs.'),
   ('Podium parking','Two or three levels of structure below grade, surrounded by earth and concrete. Nowhere on '
    'a Jersey City site fails more reliably than the lowest parking level.'),
   ('Waterfront siting','A tower on the Hudson can sit in the shadow of its own neighbours relative to the donor '
    'site. Which way the roof antenna points matters more here than almost anywhere in the state.')],
  'Hudson County density, a fire department that works high-rise buildings constantly, and some of the '
  'newest towers in the state. New Jersey sets the coverage requirement by adopting the International Fire Code '
  'with state amendments, but Jersey City administers it &mdash; so call the fire prevention bureau and ask what '
  'they expect on your project before anyone quotes you equipment. Here is <a href="/errcs-requirements/">what the codes actually require</a>.',
  [('The stair cores','Climbed by responders, furthest from any exterior wall, and held to the higher coverage percentage. On a Jersey City tower this is the first place readings collapse.'),
   ('The lowest parking level','Two or three decks down, surrounded by earth and structure. Nothing on a podium site fails more reliably.'),
   ('The donor path','Which way the roof antenna points, and what is between it and the tower. On the waterfront a neighbouring building can undo an otherwise sound design.')])

NEWARK_BODY = local_body(
  'Newark is the most mixed building stock in New Jersey, which means there is no single reason buildings here '
  'fail their radio test. A downtown tower, a port warehouse and a century-old masonry block each fail '
  'differently, and each needs a different system.',
  [('Downtown and institutional','Office towers, hospitals and university buildings with deep floor plates and '
    'concrete cores. Basements, plant rooms and lift shafts are where the readings collapse.'),
   ('Port and airport warehousing','Enormous steel-clad footprints where the metal envelope is the problem. The '
    'signal is often fine at the dock doors and gone in the middle of the floor.'),
   ('Older masonry stock','Thick brick and later retrofits layered on top. Survey results here are less '
    'predictable than in new construction, so measuring matters more, not less.')],
  'Newark fire prevention covers an unusual spread of building types, and what is asked of a port '
  'warehouse is not what is asked of a downtown tower. The requirement itself comes from the International Fire '
  'Code as adopted with New Jersey amendments; how it is applied is a local conversation worth having early. '
  'Here is <a href="/errcs-requirements/">what the codes actually require</a>.',
  [('The middle of the floor','In a steel-clad warehouse the signal is usually fine at the dock doors and gone forty metres in. Perimeter readings tell you very little here.'),
   ('Basements and plant rooms','Downtown and institutional buildings fail below grade long before they fail upstairs, and those are areas held to the stricter percentage.'),
   ('Whatever was added later','Older masonry stock has usually been altered more than once. Survey results are less predictable, which is an argument for measuring rather than estimating.')])

HOBOKEN_BODY = local_body(
  'A square mile of dense building stock, most of it older than the code, with new waterfront towers in between. '
  'Hoboken concentrates nearly every radio coverage problem into a very small area.',
  [('Below grade, everywhere','Hoboken builds down because it cannot build out, and it sits in a flood zone, so '
    'below-grade levels are heavily built. Those are the levels that fail.'),
   ('Brownstone and mid-rise','Masonry party walls and narrow light wells. Signal gets into the front of a '
    'building and not the back.'),
   ('New waterfront towers','Concrete and glass construction with the same stair-core weakness as any modern '
    'high-rise, plus a donor path that has to work across the river.')],
  'Hoboken is among the New Jersey municipalities that have adopted in-building coverage language of '
  'their own rather than relying on the state code alone. We do not interpret ordinances &mdash; confirm the '
  'current version and whether your building is in scope with Hoboken fire prevention, because they are amended '
  'and the answer changes what you need. Here is <a href="/errcs-requirements/">what the codes actually require</a>.',
  [('Everything below grade','The town builds down rather than out and sits in a flood zone, so there is a lot of it and it is heavily used. It fails first and it fails hardest.'),
   ('The back of the building','Masonry party walls and narrow light wells mean signal reaches the street side and not the rear. Common across the older stock.'),
   ('Across the river','A waterfront tower has a donor path that has to work over open water and around neighbours. Worth checking before the design is fixed.')])

TR_BODY = local_body(
  'Ocean County is where we are based, and the building stock is nothing like North Jersey. Lower density, more '
  'single-storey footprint, and a lot of recent institutional and warehouse construction that fails for '
  'straightforward reasons.',
  [('Schools and healthcare','Long single-storey or low-rise buildings with concrete block construction and '
    'interior corridors far from any exterior wall. Coverage holds at the perimeter and fades toward the middle.'),
   ('Assisted living and senior housing','A lot of it in this county, often with sprawling floor plates, and the '
    'areas that must stay covered are exactly where residents cannot evacuate quickly.'),
   ('Parkway warehousing','Large steel buildings along the corridor, same metal-envelope problem as the northern '
    'distribution stock but usually further from a donor site, which makes the roof antenna work harder.')],
  'Ocean County alone has dozens of municipalities and each has its own fire official, so being local '
  'here means knowing which one you are dealing with. The coverage requirement comes from the International Fire '
  'Code as adopted with New Jersey amendments, and the municipality administers it. Here is <a href="/errcs-requirements/">what the codes actually require</a>.',
  [('Interior corridors','Long low-rise buildings hold coverage near the exterior walls and lose it toward the middle, which is exactly where schools and care facilities put the corridors that matter.'),
   ('Rooms residents cannot leave quickly','In assisted living the areas that must stay covered and the areas hardest to cover are often the same rooms.'),
   ('Distance to the donor site','Parkway warehousing is frequently further from a tower than northern stock, which puts more work on the roof antenna and makes its aim less forgiving.')])

PAGES = [
 dict(slug='errc-systems', fig='fig-errc',
   fig_alt='Amplifier, battery backup cabinet and system records box installed on the concrete core wall of a high-rise lobby.',
   title='ERRCS Installation &amp; Testing in NJ, NY &amp; PA | FirstComms',
   desc='ERRCS installation, testing and yearly compliance across NJ, NY and PA. Designed and installed by our own crew, tested to IFC 510 and NFPA 1225.',
   h1='ERRCS installation &amp; testing: <span class="hl">pass the fire department&rsquo;s radio test</span>.',
   lede='We test, design and install ERRCS &mdash; emergency responder radio communication systems, also called ERRC, ERCES, '
        'public safety DAS or BDA systems &mdash; for buildings across New Jersey, New York and Pennsylvania. If a fire official or inspector has flagged '
        'your building, we measure it first: some buildings already pass.',
   crumb='ERRCS installation', body=errc_body, service_name='ERRCS installation, testing and compliance',
   faqs=[
     ('What does ERRCS stand for?','Emergency Responder Radio Communication System. You will also see ERRC, for Emergency '
      'Responder Radio Coverage. Both describe the requirement — that firefighters and police can use their handheld radios '
      'anywhere inside a building — and the system installed to meet it.'),
     ('Is an ERRCS the same as a <a href="/bda-systems/">BDA</a> or a <a href="/public-safety-das/">public safety DAS</a>?','For practical purposes, yes. ERRCS and ERRC name the requirement '
      'and the system; the BDA (bi-directional amplifier) is the main piece of equipment in it; public safety DAS is another name '
      'for the same installation. A quote for one and a spec for another are usually the same job.'),
     ('Who decides whether my building needs one?','Your local fire official has the final say. Codes such as IFC 510 and '
      'NFPA 1225 set the benchmark, but the authority signing off on your building applies it. That is why we test to the '
      'standard your jurisdiction actually uses rather than a generic one.'),
     ('Can my building pass without installing anything?','Yes, and some do. If the existing signal already meets the benchmark '
      'throughout, you get the report and install nothing. That is the honest reason to test before buying equipment.'),
     ('Will this hold up my certificate of occupancy?','It can. Radio coverage is commonly checked before final sign-off, so a '
      'missing or failed test is one of the few things that can keep a finished building empty. Testing early is much cheaper '
      'than testing late.'),
     ('Do you handle the permit?','Yes. We are turnkey: testing, design, installation, the permit drawings and documentation, '
      'and fire department sign-off are all part of the job, so you have one company to deal with from first test to certification.'),
     ('Is ERCES the same thing as ERRCS?','Yes. ERCES stands for Emergency Responder Communication Enhancement System and ERRCS for Emergency Responder Radio Communication System. Different jurisdictions and manufacturers settled on different acronyms for the same installation, and you will see both in code documents and on quotes. If a fire official has written either on your plans, this is the work they mean.'),
     ('Does this apply to existing buildings, or only new construction?','Both. It comes up most often on new construction, '
      'because coverage is checked before the certificate of occupancy and that gives it a hard deadline. But the requirement '
      'is about the building, not its age. Existing buildings get caught by it during renovations, a change of use, or simply '
      'when a fire official tests the building and it fails. If you own an occupied building that has never been tested, you '
      'do not currently know whether it passes.'),
   ]),
 dict(slug='bda-systems', fig='fig-bda',
   fig_alt='Fire alarm panel, amplifier enclosure and battery backup cabinet mounted together on an equipment room wall.',
   title='Public Safety BDA Installation in NJ, NY &amp; PA | FirstComms',
   desc='Public safety BDA design and installation across NJ, NY and PA. Class A and Class B amplifiers, UL 2524 listed, commissioned against a grid test.',
   h1='BDA system installation: <span class="hl">public safety BDAs</span> that fix in-building radio coverage.',
   lede='We design and install public safety BDA systems &mdash; the bi-directional amplifiers that get a building through its '
        'radio coverage test &mdash; across New Jersey, New York and Pennsylvania, with our own crew. Below: what goes in one, Class A versus Class B, '
        'and what installation involves.',
   crumb='BDA system installation', service_name='BDA system design and installation', body=bda_body,
   faqs=[
     ('Is a BDA the same thing as an ERRC system?','In everyday use, yes. ERRC is the requirement, BDA is the main piece of '
      'equipment used to meet it, and public safety DAS is another name for the same installation. If someone quoted you for '
      'one and someone else specified the other, they are talking about the same job.'),
     ('What does a BDA system cost?','It depends on the size of the building, how many floors need covering and how strong the '
      'outside signal is — a weak donor signal means more equipment. Anyone giving a firm number before testing is guessing. '
      'We price it once the test says what is actually needed.'),
     ('What is the difference between Class A and Class B?','Class A amplifies only the specific channels your responders use. '
      'Class B amplifies the whole band. Class A is cleaner, less likely to interfere with the public safety network and easier '
      'to get approved; Class B is cheaper. Some jurisdictions will not accept Class B at all.'),
     ('Does the equipment need to be UL listed?','Yes. UL 2524 is the product standard for this equipment, and hardware that is '
      'not listed to it will not be accepted at inspection no matter how it performs on the day.'),
     ('Do you use subcontractors?','No. Design and installation are done by our own crew. It is the main reason we can stand '
      'behind the commissioning results rather than pointing at someone else when a system does not perform.'),
     ('Can a BDA interfere with the public safety network?','A badly configured one can. An amplifier set too broad or driven '
      'too hard can raise the noise floor for the very network it is meant to support, which is why jurisdictions care so much '
      'about how these are specified and commissioned. It is also the practical argument for Class A over Class B — amplifying '
      'only the channels in use rather than the whole band. The protection is measurement: the finished system is commissioned '
      'against the same grid used to test the building, so what it actually does is documented rather than assumed.'),
     ('How disruptive is this in an occupied building?','Most of the work is cable — risers, ceilings, stairwells. The equipment '
      'itself goes in quickly. In an occupied building the schedule is driven by access rather than by the installation: which '
      'areas we can be in, at what hours, and how much notice tenants need. It is worth raising at the survey, because it '
      'changes the sequence of the work more than it changes the price.'),
   ]),
 dict(slug='rf-testing', fig='fig-rf',
   fig_alt='Two firefighters using handheld radios beside the installed amplifier and battery cabinets in an equipment corridor.',
   title='Radio Coverage &amp; ERRCS Testing in NJ, NY &amp; PA | FirstComms',
   desc='ERRCS and radio coverage testing across NJ, NY and PA. Grid testing, signal strength and intelligibility, with a written report for your fire official.',
   h1='ERRCS &amp; radio coverage testing: <span class="hl">a measured answer</span> on whether your building passes.',
   lede='We grid-test buildings across New Jersey, New York and Pennsylvania for emergency responder radio coverage. You get a written, defensible '
        'pass or fail for your fire official &mdash; and if the building already passes, that is the end of it.',
   crumb='ERRCS &amp; radio coverage testing', service_name='Emergency responder radio coverage testing', body=rf_body,
   faqs=[
     ('How long does a test take?','Most buildings are measured in a day; large or complex ones take longer. The written report '
      'usually follows within a few days.'),
     ('What happens if my building fails?','The same measurements that show the failure show the fix — how much gain is needed '
      'and roughly where antennas have to go. That data becomes the system design, so a failed test is not wasted money.'),
     ('Do I need to test every year?','Yes, annual testing is generally required once a system is in, and it is the building '
      'owner&rsquo;s responsibility rather than the installer&rsquo;s. We do the yearly test, replace batteries when due and keep '
      'the records ready for the fire official.'),
     ('When in a project should we test?','Before the inspection is booked. Testing during construction tells you whether you '
      'need to budget for a system at all, and avoids finding out the week your certificate of occupancy is due.'),
     ('What does the report contain?','Grid-by-grid readings, signal strength in both directions, intelligibility scoring, and a '
      'plain pass or fail against the benchmark your jurisdiction applies — in a form you can hand to the fire official.'),
     ('What if the county changes its radio system later?','It depends what changes. A move to different channels can mean a '
      'channelised system needs re-tuning; a wider change can mean more than that. This is one of the practical reasons the '
      'annual test matters — a system that has quietly stopped matching the network it is amplifying turns up at the yearly '
      'test rather than during an emergency.'),
   ]),
 dict(slug='errcs-inspection-repair', fig='fig-rf',
   fig_alt='Two firefighters using handheld radios beside the installed amplifier and battery cabinets in an equipment corridor.',
   title='ERRCS &amp; BDA Inspection &amp; Repair in NJ, NY &amp; PA | FirstComms',
   desc='Annual ERRCS inspection, BDA repair and retesting across NJ, NY and PA. Failed inspection or a fault on the panel? We test, repair and document it.',
   h1='ERRCS &amp; BDA inspection and repair: <span class="hl">back in compliance</span>, with the paperwork to prove it.',
   lede='Failed fire inspection, a fault on the annunciator panel, or a yearly ERRCS test coming due? We test the building, '
        'repair or re-tune the BDA system, and give you a written result for your fire official &mdash; across New Jersey, New York and Pennsylvania.',
   crumb='ERRCS inspection &amp; repair', service_name='ERRCS and BDA annual inspection, testing and repair', body=repair_body,
   faqs=[
     ('Do I need to test my ERRCS every year?','Yes, annual testing is generally required once a system is in, and it is the '
      'building owner&rsquo;s responsibility rather than the installer&rsquo;s. We do the yearly test, replace batteries when '
      'due and keep the records ready for the fire official.'),
     ('Can you work on a system someone else installed?','Tell us what is in the building and what happened. The first step '
      'is the same either way: measure what the system is actually delivering.'),
     ('My building failed its radio test. What now?','The same measurements that show the failure show the fix &mdash; how much '
      'gain is needed and roughly where antennas have to go. If there is already a system, that usually means finding the '
      'part that has stopped doing its job.'),
     ('What if the county changed its radio system?','A move to different channels can mean a channelised system needs '
      're-tuning; a wider change can mean more than that. A system that has quietly stopped matching the network it amplifies '
      'shows up at the yearly test rather than during an emergency.'),
   ]),
 dict(slug='public-safety-das', fig='fig-das',
   fig_alt='Two firefighters with handheld radios beside an installed amplifier and distribution cabling in a building service room.',
   title='Public Safety &amp; Emergency DAS Systems in NJ | FirstComms',
   desc='What a public safety DAS is, how it differs from cellular DAS, and where the antennas go. Emergency DAS design and installation across NJ, NY and PA.',
   h1='Public safety distributed antenna systems: <span class="hl">getting the signal to every floor</span>.',
   lede='A public safety DAS &mdash; also called an emergency DAS system &mdash; is the antenna network that '
        'carries fire and police radio through a building. We design and install them across New Jersey, New '
        'York and Pennsylvania, starting from a measurement rather than a floor plan.',
   crumb='Public safety DAS', service_name='Public safety distributed antenna system design and installation',
   body=das_body,
   faqs=[
     ('Is a public safety DAS the same thing as an ERRCS or a BDA?','They describe different parts of one '
      'installation. ERRCS is the requirement, the BDA is the amplifier that meets it, and the DAS is the antenna '
      'network that spreads the amplified signal through the building. In everyday use people say all three to mean '
      'the finished system, so a quote for any of them is usually a quote for the same job.'),
     ('Is this the same as the DAS that improves cell phone signal?','No, and it is the most common mix-up in this '
      'trade. A cellular DAS carries the carrier bands so phones work indoors; a public safety DAS carries the fire '
      'and police radio bands and exists because fire code requires it. Different frequencies, different equipment, '
      'different approval. A building can have excellent cell service and still fail its radio coverage test.'),
     ('How many antennas will my building need?','It comes out of the test, not the square footage. What the '
      'building is made of matters more than how big it is &mdash; concrete, below-grade levels and lift shafts eat '
      'signal, while a steel-and-glass floor plate of the same size may need far less. Anyone quoting an antenna '
      'count before measuring is guessing.'),
     ('Can a DAS be added to a building that is already finished and occupied?','Yes, and a good share of this work '
      'is exactly that. The constraint is cable routing rather than the equipment: which risers and ceilings we can '
      'get into, at what hours, and how much notice tenants need. It is worth raising at the survey, because it '
      'changes the sequence of the work more than it changes the price.'),
     ('Does the cabling have to be fire-rated?','Usually some of it does. The point of the system is that it keeps '
      'working while a building is on fire, so codes commonly require the distribution to survive for a set period '
      '&mdash; through rated cable, protected pathways, or both, depending on where it runs. Your local fire '
      'official sets the standard that applies to your building.'),
   ]),
 dict(slug='errcs-requirements', fig='fig-req',
   fig_alt='A system records document box beside the amplifier and battery backup cabinet on an equipment room wall.',
   title='ERRCS Requirements &amp; BDA Testing Rules | FirstComms',
   desc='What the codes actually require: signal strength, intelligibility, 95% and 99% coverage, UL 2524, supervision, standby power and annual testing.',
   h1='ERRCS requirements: <span class="hl">what the codes actually ask for</span>.',
   lede='The numbers a building is measured against, in one place &mdash; signal strength, intelligibility, how '
        'much of the building has to pass, and what the installed system itself has to satisfy. General guidance '
        'rather than a code interpretation: your local fire official sets what applies to your building.',
   crumb='ERRCS requirements', service_name='ERRCS and BDA compliance testing',
   body=req_body,
   faqs=[
     ('What are the ERRCS requirements, in short?','That emergency responders can use their handheld radios '
      'throughout the building. In practice that becomes four numbers: signal strength at or above roughly '
      '&minus;95 dBm in both directions, audio intelligible enough to score about 3.0 on the Delivered Audio '
      'Quality scale, 95% of general areas passing, and 99% of critical areas. The equipment then has its own '
      'requirements on top of that.'),
     ('What signal strength does a building need to pass?','Around &minus;95 dBm is the common floor, measured '
      'inbound from the tower and outbound back to it. Both matter and they fail independently. The exact figure '
      'and the method come from the standard your jurisdiction has adopted, so confirm it with your fire official '
      'before anyone quotes against a number.'),
     ('What counts as a critical area?','Typically the fire command centre, exit stairs and passageways, elevator '
      'lobbies, fire pump and generator rooms, areas of refuge and anything below grade &mdash; the places '
      'responders work when things have gone wrong. They are usually held to 99% rather than 95%, and they are '
      'also where buildings most often fail.'),
     ('How often does the system have to be tested?','Annually in most jurisdictions once a system is installed, '
      'and the obligation is the building owner&rsquo;s rather than the installer&rsquo;s. The test confirms the '
      'system still delivers the coverage it was certified for, batteries are replaced on a cycle, and the record '
      'is kept where the fire official can ask for it.'),
     ('Do I need permission to rebroadcast the radio signal?','Generally yes. Federal rules require consent from '
      'the holder of the licence for those frequencies before a signal booster rebroadcasts them, and most '
      'building owners have never heard of this until it comes up. Ask early who is handling it on your project '
      '&mdash; it is not automatically the installer, and it is not something to discover at inspection.'),
   ]),
 dict(slug='errcs-testing-jersey-city', related=False, fig='fig-das',
   fig_alt='Installed amplifier, battery backup cabinet and panels on an equipment room wall.',
   title='ERRCS &amp; BDA Testing in Jersey City, NJ | FirstComms',
   desc='Emergency responder radio coverage testing and BDA installation for Jersey City high-rise, residential and below-grade buildings. Serving Hudson County from Toms River.',
   h1='ERRCS testing and BDA installation in <span class="hl">Jersey City</span>.',
   lede='Radio coverage testing and emergency responder systems for Jersey City buildings &mdash; towers, podium parking and the stair cores that fail first. New Jersey adopts the International Fire Code with state amendments through the Department of Community Affairs rather than verbatim, and individual municipalities can adopt their own ordinances on top. Your fire official decides what applies to your building.',
   crumb='Jersey City', service_name='ERRCS and BDA testing and installation',
   body=JC_BODY,
   faqs=[
     ('Does my Jersey City building need an ERRCS?','Only a test answers that. Newer high-rise construction fails more often than owners expect, because concrete cores and below-grade parking block signal regardless of how new the building is. Confirm with Jersey City fire prevention whether a test is required on your project, then measure before anyone quotes equipment.'),
     ('Do you cover Hudson County?','Yes. We work across New Jersey, New York and Pennsylvania from Toms River, and Hudson County is routine for us.'),
     ('What usually fails in a tower here?','Exit stairs and the lowest parking level, in that order. Both are critical areas held to a higher coverage percentage than the rest of the building, so a building can be fine everywhere a tenant goes and still fail.'),
   ]),
 dict(slug='errcs-testing-newark', related=False, fig='fig-bda',
   fig_alt='Installed amplifier, battery backup cabinet and panels on an equipment room wall.',
   title='ERRCS &amp; BDA Testing in Newark, NJ | FirstComms',
   desc='Emergency responder radio coverage testing and BDA installation in Newark — downtown towers, port and airport warehousing, hospitals and older masonry stock.',
   h1='ERRCS testing and BDA installation in <span class="hl">Newark</span>.',
   lede='Radio coverage testing and emergency responder systems for Newark buildings, from downtown towers to port and airport warehousing. New Jersey adopts the International Fire Code with state amendments through the Department of Community Affairs rather than verbatim, and individual municipalities can adopt their own ordinances on top. Your fire official decides what applies to your building.',
   crumb='Newark', service_name='ERRCS and BDA testing and installation',
   body=NEWARK_BODY,
   faqs=[
     ('Does a warehouse need an ERRCS?','Often, and the reason surprises people: it is the steel envelope rather than the size. Coverage can be fine at the dock doors and gone in the middle of the floor. Newark has a lot of this stock near the port and airport, and it fails as readily as a high-rise.'),
     ('Our building is from the 1920s. Does the requirement apply?','Ask Newark fire prevention. Many ordinances are written around new construction and significant renovation rather than requiring a blanket retrofit, but a change of use or a major alteration can bring an older building into scope.'),
     ('How long does a test take in a large building?','Usually a day for most buildings; a large or complex one takes longer. The written report normally follows within a few days.'),
   ]),
 dict(slug='errcs-testing-hoboken', related=False, fig='fig-errc',
   fig_alt='Installed amplifier, battery backup cabinet and panels on an equipment room wall.',
   title='ERRCS &amp; BDA Testing in Hoboken, NJ | FirstComms',
   desc='Emergency responder radio coverage testing and BDA installation in Hoboken. Below-grade levels, brownstone stock and waterfront towers, with the local ordinance to check.',
   h1='ERRCS testing and BDA installation in <span class="hl">Hoboken</span>.',
   lede='Radio coverage testing and emergency responder systems for Hoboken buildings &mdash; a square mile with nearly every coverage problem in it. New Jersey adopts the International Fire Code with state amendments through the Department of Community Affairs rather than verbatim, and individual municipalities can adopt their own ordinances on top. Your fire official decides what applies to your building.',
   crumb='Hoboken', service_name='ERRCS and BDA testing and installation',
   body=HOBOKEN_BODY,
   faqs=[
     ('Does Hoboken have its own radio coverage ordinance?','Hoboken is among the New Jersey municipalities that have adopted their own in-building coverage language rather than relying on the state code alone. We do not interpret ordinances &mdash; confirm the current version and whether your building is in scope with Hoboken fire prevention directly, because they get amended.'),
     ('Why do Hoboken basements fail so consistently?','Because there are so many of them and they are so deep. The town builds down rather than out and sits in a flood zone, so below-grade levels are heavily built and heavily used. Earth and concrete between a radio and the outside world is the whole problem.'),
     ('Can you work in an occupied building?','Yes, and most Hoboken work is. The constraint is access and hours rather than the equipment, so it is worth raising at the survey.'),
   ]),
 dict(slug='errcs-testing-toms-river', related=False, fig='fig-req',
   fig_alt='Installed amplifier, battery backup cabinet and panels on an equipment room wall.',
   title='ERRCS &amp; BDA Testing in Toms River, NJ | FirstComms',
   desc='Emergency responder radio coverage testing and BDA installation in Toms River and across Ocean County. Schools, healthcare, assisted living and Parkway warehousing.',
   h1='ERRCS testing and BDA installation in <span class="hl">Toms River</span> and Ocean County.',
   lede='Radio coverage testing and emergency responder systems across Ocean County, from the office we actually work out of at 1390 Lakewood Rd. New Jersey adopts the International Fire Code with state amendments through the Department of Community Affairs rather than verbatim, and individual municipalities can adopt their own ordinances on top. Your fire official decides what applies to your building.',
   crumb='Toms River', service_name='ERRCS and BDA testing and installation',
   body=TR_BODY,
   faqs=[
     ('Are you actually local to Toms River?','Yes &mdash; 1390 Lakewood Rd, Toms River. It matters most when something fails and a retest has to happen before an inspection date rather than next month.'),
     ('Do you cover the rest of Ocean County?','Yes, and the surrounding counties. Ocean County alone has dozens of municipalities, each with its own fire official, which is why we confirm the local requirement before specifying anything.'),
     ('Why do schools and senior housing fail?','Long low-rise floor plates with concrete block construction. Coverage holds near the exterior walls and fades toward the interior corridors, which is exactly where the areas that have to stay covered tend to be.'),
   ]),
]

for p in PAGES:
    html = page(p['slug'], p['title'], p['desc'], p['h1'], p['lede'],
                p['crumb'], p['body'], p['faqs'], p['service_name'],
                p['fig'], p['fig_alt'], p.get('related', True))
    d = os.path.join(OUT, p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(html)

    # Its own thank-you page, in its own directory. This is what makes a 404
    # after submitting impossible: the relative redirect, the hardcoded absolute
    # redirect and the file on disk now all agree, whatever JavaScript does.
    ty = open(os.path.join(OUT, 'thank-you.html')).read()
    ty = ty.replace("event_label: '/'", f"event_label: '/{p['slug']}/'")
    ty = ty.replace('href="index.html"', f'href="/{p["slug"]}/"')
    open(os.path.join(d, 'thank-you.html'), 'w').write(ty)

    print(f"wrote {p['slug']}/index.html  {len(html)} bytes  + thank-you.html")
