"""Generates the static pages for the Bluff Signs site. Run:  python build.py
Edit the copy/photos below, re-run, and the .html files next to this script are rewritten."""
import os
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
PHONE, PHONE_HREF = "(573) 785-8040", "tel:+15737858040"
EMAIL = "info@bluffsigns.com"
ADDR1, ADDR2 = "4005 South Westwood Blvd.", "Poplar Bluff, Missouri 63901"
MAPS = "https://www.google.com/maps/search/?api=1&query=Bluff+Signs+4005+South+Westwood+Blvd+Poplar+Bluff+MO+63901"

NAV = [
    ("exterior-signage.html", "Exterior Signage"),
    ("interior-signage.html", "Interior Signage"),
    ("emc.html", "EMC"),
    ("vinyl-wraps-graphics.html", "Vinyl Wraps & Graphics"),
    ("installation-repair.html", "Installation & Repair"),
    ("contact-us.html", "Contact Us"),
]


def img(name, alt, cls="", lazy=True):
    c = f' class="{cls}"' if cls else ""
    l = ' loading="lazy"' if lazy else ""
    return f'<img src="assets/img/{name}.jpg" alt="{escape(alt)}"{c}{l}>'


def layout(filename, title, desc, body):
    current = ' aria-current="page"'
    nav = "\n".join(
        f'        <a href="{h}"{current if h == filename else ""}>{escape(t)}</a>' for h, t in NAV
    )
    foot_links = "\n".join(f'          <li><a href="{h}">{escape(t)}</a></li>' for h, t in NAV[:5])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <link rel="icon" href="assets/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Anton&family=Epilogue:wght@400;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap">
      <a class="logo" href="index.html"><img src="assets/logo.png" alt="Bluff Signs, Premium Sign Solutions" width="182" height="52"></a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
      <nav class="nav" id="nav" aria-label="Main">
{nav}
        <a class="btn" href="quote.html">Get a Quote</a>
      </nav>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="cols">
        <div>
          <img src="assets/logo.png" alt="Bluff Signs" width="196" height="56">
          <p>Custom signage designed, built, installed and serviced from Poplar Bluff, Missouri.</p>
        </div>
        <div>
          <h4>Services</h4>
          <ul>
{foot_links}
          </ul>
        </div>
        <div>
          <h4>Visit</h4>
          <ul>
            <li><a href="{MAPS}" target="_blank" rel="noopener">{ADDR1}<br>{ADDR2}</a></li>
          </ul>
        </div>
        <div>
          <h4>Contact</h4>
          <ul>
            <li><a href="{PHONE_HREF}">{PHONE}</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="https://www.facebook.com/BluffSigns" target="_blank" rel="noopener">Facebook</a></li>
            <li><a href="https://www.instagram.com/bluffsigns/" target="_blank" rel="noopener">Instagram</a></li>
            <li><a href="https://www.tiktok.com/@bluffsigns" target="_blank" rel="noopener">TikTok</a></li>
          </ul>
        </div>
      </div>
      <p class="legal">&copy; 2026 Bluff Signs. Member of the Tri-State Sign Association and the International Sign Association.</p>
    </div>
  </footer>
  <div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo"><button type="button">Close</button><img alt=""></div>
  <script src="assets/site.js"></script>
</body>
</html>
"""


def gallery(items):
    figs = "\n".join(
        f'        <figure><button type="button" aria-label="Enlarge photo: {escape(cap)}">{img(n, cap)}</button><figcaption>{escape(cap)}</figcaption></figure>'
        for n, cap in items
    )
    return f'      <div class="gallery">\n{figs}\n      </div>'


def cta(type_key=None, heading="Ready to talk about your sign?", text="Tell us what you have in mind and we will get back to you with next steps."):
    q = f"quote.html?type={type_key}" if type_key else "quote.html"
    return f"""    <section class="cta">
      <div class="wrap">
        <div>
          <h2>{heading}</h2>
          <p>{text}</p>
        </div>
        <div class="btn-row">
          <a class="btn dark" href="{q}">Start a Quote</a>
          <a class="btn outline" href="{PHONE_HREF}">Call {PHONE}</a>
        </div>
      </div>
    </section>"""


def service_page(filename, title, eyebrow, h1, hero, hero_alt, intro, body_html, side, side_alt, gal, type_key, desc, hero_cls="hero-img"):
    body = f"""    <section class="hero page-hero">
      {img(hero, hero_alt, hero_cls, lazy=False)}
      <div class="wrap">
        <span class="eyebrow">{eyebrow}</span>
        <h1>{h1}</h1>
        <div class="btn-row"><a class="btn" href="quote.html?type={type_key}">Get a Quote</a></div>
      </div>
    </section>
    <section>
      <div class="wrap split">
        <div class="copy">
          <div class="rule"></div>
          {intro}
          {body_html}
        </div>
        <div class="photo">{img(side, side_alt)}</div>
      </div>
    </section>
    <section class="paper">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow dark">Our work</span>
          <h2>Recent {escape(title).lower() if title != "EMC" else "message center"} projects</h2>
        </div>
{gallery(gal)}
      </div>
    </section>
{cta(type_key)}"""
    return layout(filename, f"{title} | Bluff Signs", desc, body)


pages = {}

# ---------------- Home ----------------
svc_cards = [
    ("exterior-signage.html", "ext-southern-bank", "Exterior Signage", "Channel letters, monument, pylon and awning signs that get your business seen."),
    ("vinyl-wraps-graphics.html", "wrap-ems", "Vinyl Wraps & Graphics", "Vehicle, boat and trailer wraps, window graphics and wall murals."),
    ("interior-signage.html", "int-robertson", "Interior Signage", "Lobby signs, wayfinding and branded spaces."),
    ("emc.html", "emc-dexter", "Electronic Message Centers", "LED displays you can update from anywhere."),
    ("installation-repair.html", "inst-prestige", "Installation & Repair", "Crane and bucket truck crews for installs, service and lighting."),
]
cards = "\n".join(
    f"""        <a class="svc" href="{h}">
          {img(i, t)}
          <div class="svc-body"><h3>{escape(t)}</h3><p>{d}</p><span>Learn more &rarr;</span></div>
        </a>"""
    for h, i, t, d in svc_cards
)
home = f"""    <section class="hero">
      {img("hero-shop", "The Bluff Signs shop in Poplar Bluff with a freshly wrapped truck parked out front", "hero-img", lazy=False)}
      <div class="wrap">
        <span class="eyebrow">Premium sign solutions &middot; Poplar Bluff, Missouri</span>
        <h1>Transform your look with <em>custom signage</em></h1>
        <p>Welcome to a place where your aspirations find their voice in brilliant visual displays. Our signage solutions are designed to not just meet your needs, but to connect with your audience on a personal level, ensuring every message is heard loud and clear.</p>
        <div class="btn-row">
          <a class="btn" href="quote.html">Get a Quote</a>
          <a class="btn ghost" href="#services">See What We Do</a>
        </div>
      </div>
    </section>
    <div class="trust">
      <div class="wrap">
        <div><strong>Since 2021</strong>Carrying on a 21-year sign business</div>
        <div><strong>ISA Member</strong>International Sign Association</div>
        <div><strong>TSSA Member</strong>Tri-State Sign Association</div>
        <div><strong>Start to finish</strong>Design, fabrication, installation, repair</div>
      </div>
    </div>
    <section id="services">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow dark">What we do</span>
          <h2>Signs for every side of your business</h2>
        </div>
        <div class="services">
{cards}
        </div>
      </div>
    </section>
    <section class="paper">
      <div class="wrap split">
        <div class="photo">{img("inst-trucks", "Two Bluff Signs bucket trucks installing channel letters on a car wash")}</div>
        <div class="copy">
          <span class="eyebrow dark">Inside our world</span>
          <h2>More than just a sign</h2>
          <p>Bluff Signs was established in 2021 after taking over a 21 year business. We are Tri-State Sign Association and International Sign Association members.</p>
          <p>At our core, we believe that quality signage means more than just a sign; it's about creating inviting spaces that reflect the heart and soul of your brand. Our dedicated team is here to guide you every step of the way, ensuring that your vision is brought to life with passion and precision.</p>
          <div class="btn-row"><a class="btn on-light" href="contact-us.html">Visit the Shop</a></div>
        </div>
      </div>
    </section>
    <section class="dark-band">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">How a project goes</span>
          <h2>From first call to lights on</h2>
        </div>
        <ol class="steps">
          <li><h3>Tell us about it</h3><p>Send a quote request or call the shop. We ask about your goals, location and budget.</p></li>
          <li><h3>Design</h3><p>We draw up your sign so you can see how it will look before anything gets built.</p></li>
          <li><h3>Build</h3><p>Your sign, wrap or graphics are produced and checked in our Poplar Bluff shop.</p></li>
          <li><h3>Install &amp; service</h3><p>Our crews handle placement, mounting and local regulations, and we stay on call for repairs.</p></li>
        </ol>
      </div>
    </section>
    <section>
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow dark">Recent work</span>
          <h2>Seen around the region</h2>
        </div>
{gallery([
    ("ext-hurricane", "Channel letters"), ("wrap-boat", "Boat wrap"), ("int-dayone", "Backlit lobby sign"),
    ("emc-dexter-close", "Electronic message center"), ("wrap-advantage", "Fleet graphics"), ("ext-myrtles", "Pole sign"),
    ("win-flowers", "Window graphics"), ("school-clarkton", "School window wraps"), ("ext-sterling", "Building signage and lighting"),
])}
      </div>
    </section>
{cta()}"""
pages["index.html"] = layout("index.html", "Bluff Signs", "Custom exterior and interior signs, electronic message centers, vinyl wraps, installation and repair from Poplar Bluff, Missouri.", home)

# ---------------- Exterior ----------------
pages["exterior-signage.html"] = service_page(
    "exterior-signage.html", "Exterior Signage", "Exterior signage", "Get seen from the street",
    "ext-hurricane", "Channel letter sign and mascot on a blue car wash building",
    "<p>Exterior signs are installed outside buildings or structures and play a crucial role in business visibility and communication. They are designed to identify a business, provide essential information, guide or direct people, and/or promote products or services.</p>",
    """<p>These signs come in various forms, including:</p>
          <ul class="checks">
            <li><strong>Wall-mounted signs</strong> &ndash; attached directly to the building fa&ccedil;ade</li>
            <li><strong>Freestanding signs</strong> &ndash; such as pylon or monument signs, placed independently near entrances or roadways</li>
            <li><strong>Awning signs</strong> &ndash; integrated into or mounted on awnings for added visibility</li>
          </ul>""",
    "ext-southern-bank", "Channel letters on the brick front of a bank branch",
    [("ext-hillcrest", "Channel letters"), ("ext-pbrmc", "Directional sign"), ("ext-oakdale", "Monument sign"),
     ("ext-myrtles", "Pole sign"), ("ext-ozark-plaza", "Multi-tenant pylon"), ("ext-awning", "Awning"),
     ("ext-parc", "Cabinet sign"), ("ext-lemonade", "Illuminated channel letters"), ("ext-fm-billboard", "Billboard"),
     ("ext-covenant", "Pole sign"), ("ext-sterling", "Building signage"), ("ext-southern-bank", "Channel letters")],
    "exterior", "Wall-mounted, freestanding and awning signs that identify your business and bring people in.",
)

# ---------------- Interior ----------------
pages["interior-signage.html"] = service_page(
    "interior-signage.html", "Interior Signage", "Interior signage", "Make the inside match the brand",
    "int-dayone-green", "Backlit lobby sign glowing green on a white wall",
    "<p>Interior signage plays a crucial role in any business, going far beyond just aesthetics. It serves multiple key functions:</p>",
    """<ul class="checks">
            <li><strong>Guidance and Navigation:</strong> Interior signs provide clear directional cues, helping customers and visitors easily find their way around your space.</li>
            <li><strong>Information Display:</strong> They are essential for communicating important details such as exits, operating hours, and current promotions.</li>
            <li><strong>Enhanced Customer Experience:</strong> Ultimately, well-designed interior signage improves the overall customer experience by facilitating navigation, reinforcing brand messaging, and contributing to a professional, organized, and safe environment.</li>
          </ul>""",
    "int-robertson", "Backlit company logo sign mounted on an office wall",
    [("int-dayone", "Backlit lobby sign"), ("int-wayfinding", "Wayfinding"), ("int-bctc", "Dimensional lettering"),
     ("int-rockys", "Wall graphic"), ("int-family-life", "Room identification"), ("int-hallway", "Wall mural"),
     ("int-robertson", "Backlit logo sign"), ("int-dayone-green", "Color-changing halo lighting")],
    "interior", "Lobby signs, wayfinding, room signs and wall graphics that guide visitors and reinforce your brand.",
)

# ---------------- EMC ----------------
pages["emc.html"] = service_page(
    "emc.html", "EMC", "Electronic message centers", "Change your message in minutes",
    "emc-dexter", "Welcome to Dexter monument sign with a full color LED display at dusk",
    "<p>Electronic Message Centers (EMCs) are dynamic signs equipped with electronically controlled displays, primarily using Light-Emitting Diodes (LEDs). These signs are designed to showcase text, images, and other information that can be easily modified or updated remotely or automatically.</p>",
    """<p>EMCs serve various purposes, including:</p>
          <ul class="checks">
            <li><strong>Advertising</strong> &ndash; promote sales, events and new products as they happen</li>
            <li><strong>Sharing information</strong> &ndash; hours, time and temperature, announcements</li>
            <li><strong>Public communication</strong> &ndash; a clear voice for cities, schools, churches and community groups</li>
          </ul>""",
    "emc-dexter-close", "Close view of an LED message center set into a brick monument sign",
    [("emc-ozark-acres", "Pylon with message center"), ("emc-bollinger", "Full color display"), ("emc-bloomfield", "City hall display"),
     ("emc-library", "Library message center"), ("emc-dexter", "Welcome center monument"), ("emc-dexter-close", "LED display")],
    "emc", "LED electronic message centers for advertising, information and public communication, updated remotely.",
    hero_cls="hero-img hero-right",
)

# ---------------- Vinyl ----------------
pages["vinyl-wraps-graphics.html"] = service_page(
    "vinyl-wraps-graphics.html", "Vinyl Wraps & Graphics", "Vinyl wraps &amp; graphics", "Turn any surface into a statement",
    "wrap-ems", "Butler County EMS ambulance with a full vinyl wrap",
    "<p>Vinyl wraps offer a versatile solution for both personal expression and advertising. They can instantly refresh the look of a vehicle, boat or object, allowing for a complete color change that makes it appear brand new.</p>",
    """<p>Similarly, vinyl graphics can be precisely cut into various shapes and sizes to serve diverse purposes, including decorative elements, branding, or personal expression.</p>
          <p>Beyond vehicles and small surfaces, vinyl is also an excellent choice for large-scale wall murals. Custom wall murals can transform interior and exterior spaces with bold visuals, branded environments, or artistic designs.</p>
          <p>All of these options can turn a blank canvas into eye-catching statements that enhance your brand and leave a lasting impression.</p>""",
    "wrap-boat", "Boat with a blue and black vinyl wrap on a trailer",
    [("wrap-advantage", "Fleet graphics"), ("wrap-shaved-ice", "Food trailer wrap"), ("win-flowers", "Storefront window graphics"),
     ("wrap-camaro", "Color change wrap"), ("school-owensville", "School window wrap"), ("wrap-semi", "Semi trailer wrap"),
     ("win-sugar-rush", "Storefront window graphics"), ("wrap-church-van", "Vehicle lettering"), ("school-clarkton", "School window wraps"),
     ("win-lacys", "Window perf"), ("school-highland", "Entry door graphics"), ("wrap-boat", "Boat wrap")],
    "wraps", "Vehicle, boat and trailer wraps, cut vinyl graphics, window graphics and wall murals.",
)

# ---------------- Install & repair ----------------
pages["installation-repair.html"] = service_page(
    "installation-repair.html", "Installation & Repair", "Installation &amp; repair", "Installed right. Kept running.",
    "inst-champions", "Bluff Signs crane truck lifting a crew to install lettering on a new building",
    "<p>We provide installation services for a wide range of sign types, including illuminated signs, monument signs, pylon signs, channel letters, and large-format banners. We work closely with our clients to ensure precise placement, secure mounting, and adherence to all local regulations and safety standards.</p>",
    """<p>In addition to installation, Bluff Signs offers prompt and effective repair services to keep your signage in optimal condition. We understand that damaged or malfunctioning signs can detract from your business image, and our technicians are equipped to diagnose and repair various issues.</p>
          <p>We also specialize in comprehensive lighting solutions, encompassing both expert installation and reliable repair services. Our skilled technicians are adept at handling a wide array of lighting projects, from new system setups to troubleshooting and restoring existing fixtures.</p>""",
    "inst-prestige", "Bluff Signs crane truck parked in front of a salon during a storefront sign install",
    [("inst-trucks", "Channel letter install"), ("emc-bollinger", "Message center install"), ("inst-prestige", "Storefront sign install"),
     ("inst-stadium", "Stadium banner install"), ("inst-champions", "Crane install"), ("emc-library", "Message center service")],
    "repair", "Sign installation, sign repair and commercial lighting service by experienced crane and bucket truck crews.",
)

# ---------------- Contact ----------------
contact = f"""    <section class="hero page-hero">
      {img("hero-shop", "The Bluff Signs shop on South Westwood Boulevard", "hero-img", lazy=False)}
      <div class="wrap">
        <span class="eyebrow">Contact us</span>
        <h1>Stop by, call or email</h1>
      </div>
    </section>
    <section>
      <div class="wrap contact-grid">
        <div class="contact-card">
          <div class="rule"></div>
          <dl>
            <div><dt>Office cell</dt><dd><a href="{PHONE_HREF}">{PHONE}</a></dd></div>
            <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
            <div><dt>Shop</dt><dd>{ADDR1}<br>{ADDR2}</dd></div>
            <div><dt>Follow</dt><dd><a href="https://www.facebook.com/BluffSigns" target="_blank" rel="noopener">Facebook</a> &nbsp; <a href="https://www.instagram.com/bluffsigns/" target="_blank" rel="noopener">Instagram</a> &nbsp; <a href="https://www.tiktok.com/@bluffsigns" target="_blank" rel="noopener">TikTok</a></dd></div>
          </dl>
          <div class="btn-row">
            <a class="btn on-light" href="quote.html">Get a Quote</a>
            <a class="btn outline" href="{MAPS}" target="_blank" rel="noopener">Get Directions</a>
          </div>
        </div>
        <iframe class="map" title="Map showing Bluff Signs at 4005 South Westwood Blvd, Poplar Bluff" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=4005+South+Westwood+Blvd,+Poplar+Bluff,+MO+63901&output=embed"></iframe>
      </div>
    </section>
{cta(heading="Have a project in mind?", text="The quote form takes about two minutes.")}"""
pages["contact-us.html"] = layout("contact-us.html", "Contact Us | Bluff Signs", "Call (573) 785-8040, email info@bluffsigns.com or visit Bluff Signs at 4005 South Westwood Blvd, Poplar Bluff, Missouri.", contact)

# ---------------- Quote ----------------
SIGN_TYPES = [
    ("exterior", "Exterior Signage"),
    ("interior", "Interior Signage"),
    ("emc", "Electronic Message Centers"),
    ("wraps", "Wraps & Graphics"),
    ("window-wall", "Window & Wall Graphics"),
    ("banners", "Banners & Temporary Signage"),
    ("ada", "Architectural & ADA Signage"),
    ("awnings", "Awnings & Canopies"),
    ("lighting", "Commercial & Parking Lot Lighting"),
    ("repair", "Sign Repair & Maintenance"),
    ("decals", "Decals & Stickers"),
    ("unsure", "Not sure yet, I'd like a recommendation"),
]
BUDGETS = ["Under $500", "$500 to $1,500", "$1,500 to $5,000", "$5,000 to $15,000", "$15,000 or more", "Not sure yet"]
chips = "\n".join(
    f'              <label class="chip"><input type="checkbox" name="sign_types" id="q-type-{k}" data-key="{k}" value="{escape(v)}"><span>{escape(v)}</span></label>'
    for k, v in SIGN_TYPES
)
budgets = "\n".join(
    f'              <label class="chip radio"><input type="radio" name="budget" id="q-budget-{i}" value="{escape(v)}"><span>{escape(v)}</span></label>'
    for i, v in enumerate(BUDGETS)
)
quote = f"""    <section class="hero page-hero">
      {img("inst-trucks", "Bluff Signs bucket trucks at an install", "hero-img", lazy=False)}
      <div class="wrap">
        <span class="eyebrow">Free quote</span>
        <h1>Tell us about your project</h1>
        <p>Three short steps. It takes about two minutes.</p>
      </div>
    </section>
    <section class="paper">
      <div class="wrap quote-layout">
        <div class="quote-card">
          <ol class="progress" aria-label="Quote form progress">
            <li class="active" aria-current="step"><span>Step 1</span>Your contact info</li>
            <li><span>Step 2</span>Type of signage</li>
            <li><span>Step 3</span>Budget &amp; details</li>
          </ol>
          <form id="quote-form" novalidate>
            <fieldset class="step active">
              <legend>How do we reach you?</legend>
              <p class="lede">We start here so we can follow up even if you get pulled away.</p>
              <div class="fields">
                <div class="field full"><label for="q-business">Business name</label><input type="text" id="q-business" name="business_name" autocomplete="organization" required><span class="error" role="alert"></span></div>
                <div class="field full"><label for="q-name">Name of contact person</label><input type="text" id="q-name" name="contact_name" autocomplete="name" required><span class="error" role="alert"></span></div>
                <div class="field"><label for="q-phone">Phone number</label><input type="tel" id="q-phone" name="phone" autocomplete="tel" inputmode="tel" required><span class="error" role="alert"></span></div>
                <div class="field"><label for="q-email">Email address</label><input type="email" id="q-email" name="email" autocomplete="email" required><span class="error" role="alert"></span></div>
                <div class="field full"><label for="q-prefer">Best way to reach you <span class="opt">(optional)</span></label>
                  <select id="q-prefer" name="preferred_contact"><option value="">No preference</option><option>Phone call</option><option>Text message</option><option>Email</option></select></div>
              </div>
              <div class="form-nav"><span></span><button type="button" class="btn on-light" data-next>Next: Type of Signage</button></div>
            </fieldset>

            <fieldset class="step">
              <legend>What are you looking for?</legend>
              <p class="lede">Pick everything that applies.</p>
              <div class="field" id="types-field">
                <div class="chips">
{chips}
                </div>
                <span class="error" role="alert"></span>
              </div>
              <div class="form-nav"><button type="button" class="btn outline" data-back>Back</button><button type="button" class="btn on-light" data-next>Next: Budget &amp; Details</button></div>
            </fieldset>

            <fieldset class="step">
              <legend>Budget and details</legend>
              <div class="field" id="budget-field">
                <span class="label" id="budget-label">What budget do you have in mind?</span>
                <div class="chips budget" role="radiogroup" aria-labelledby="budget-label">
{budgets}
                </div>
                <span class="error" role="alert"></span>
              </div>
              <div class="fields">
                <div class="field"><label for="q-timeline">When do you need it? <span class="opt">(optional)</span></label>
                  <select id="q-timeline" name="timeline"><option value="">Choose one</option><option>As soon as possible</option><option>Within a month</option><option>In 1 to 3 months</option><option>More than 3 months out</option><option>Just exploring</option></select></div>
                <div class="field"><label for="q-location">Project city or address <span class="opt">(optional)</span></label><input type="text" id="q-location" name="project_location" autocomplete="off"></div>
                <div class="field full"><label for="q-artwork">Do you have a logo or artwork? <span class="opt">(optional)</span></label>
                  <select id="q-artwork" name="artwork"><option value="">Choose one</option><option>Yes, ready to send</option><option>I have a logo but need a sign design</option><option>No, I need design help</option></select></div>
                <div class="field full"><label for="q-details">Tell us about the project <span class="opt">(optional)</span></label><textarea id="q-details" name="details" maxlength="900" placeholder="Sizes, quantities, where it will go, anything that would help us quote it"></textarea></div>
              </div>
              <label class="hp" aria-hidden="true">Leave this field empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label>
              <div class="form-nav"><button type="button" class="btn outline" data-back>Back</button><button type="submit" class="btn on-light">Send Quote Request</button></div>
              <p class="error" id="submit-status" role="status"></p>
              <p class="fine">We only use your information to respond to this request.</p>
            </fieldset>
          </form>
          <div class="done-panel" id="quote-done">
            <div class="rule"></div>
            <h2 tabindex="-1" id="done-headline"></h2>
            <p id="done-note"></p>
            <div class="summary" id="done-summary"></div>
            <div class="btn-row"><a class="btn on-light" href="index.html">Back to Home</a></div>
          </div>
        </div>
        <aside class="aside">
          <div class="aside-box">
            <h3>Rather talk it through?</h3>
            <a href="{PHONE_HREF}">{PHONE}</a>
            <a href="mailto:{EMAIL}">{EMAIL}</a>
          </div>
          <div class="aside-box">
            <h3>What happens next</h3>
            <ol>
              <li>We review your request and call or email you back.</li>
              <li>We may visit the site to measure and take photos.</li>
              <li>You get a design and a quote to approve before we build.</li>
            </ol>
          </div>
        </aside>
      </div>
    </section>"""
pages["quote.html"] = layout("quote.html", "Get a Quote | Bluff Signs", "Request a free signage quote from Bluff Signs in Poplar Bluff, Missouri.", quote)

for name, html in pages.items():
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", name)
