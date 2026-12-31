"""Wording of the policy pages. Plain HTML, used by build.py.

Keep these true. If you ever add analytics, a form, comments, adverts, embedded
videos or anything loaded from another website, update them in the same change.
"""
UPDATED = "31 December 2026"
CONTACT = '<a href="https://www.warsaai.com/contact/">contact page on warsaai.com</a>'
GITHUB = '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>'

POLICIES = [
("privacy", "Privacy", "We do not collect any information from anyone who visits this website.", f"""
<h2>What we don’t do</h2>
<ul><li>We don’t ask for your name, email address or any other details.</li>
<li>There are no accounts, sign-up or contact forms, comments, newsletters or payments.</li>
<li>We don’t use analytics, visitor counters, adverts or tracking of any kind.</li>
<li>We don’t set any cookies.</li>
<li>We have nothing about you to keep, share or sell.</li></ul>
<h2>Our hosting company</h2>
<p>This website is hosted by GitHub Pages. Like most web hosts, GitHub logs the IP address of each visitor for security purposes. GitHub does this itself. We don’t receive those logs, can’t see them and can’t switch them off. Read {GITHUB} for how it handles them.</p>
<h2>What stays on your own device</h2>
<p>If you choose Save post, your browser remembers that choice on your device. It isn’t sent to us or to anyone else. To remove it, unsave the post or clear this site’s data in your browser. Searches also run on your device, and we never see what you search for.</p>
<h2>Links to other websites</h2>
<p>Pages link to where each post was first published, on Instagram, Facebook or the NHS website. Nothing from those websites loads here. Once you follow a link, that website’s own privacy policy applies.</p>
<h2>Contact</h2>
<p>There is no contact form here. If you write to us through the {CONTACT}, you are using a separate website, and it receives the details you type there.</p>
<h2>Your rights</h2>
<p>We hold no personal information about visitors, so we have nothing to show you, correct or delete. If you’re in the UK and have a concern about privacy, you can contact the <a href="https://ico.org.uk">Information Commissioner’s Office</a>.</p>"""),

("cookies", "Cookies", "This website does not use cookies, so there is no cookie banner.", """
<h2>Saved posts</h2>
<p>The Save post button uses your browser’s local storage, which is a small note kept on your own device. It holds only the references of the posts you saved, under the name “wellbeing-saved”. It is used only when you press the button, it does not identify you, and it isn’t sent to us.</p>
<h2>Remove it</h2>
<p>Unsave the post, or clear this site’s data in your browser settings.</p>
<h2>Other websites</h2>
<p>Websites we link to may use their own cookies once you visit them.</p>"""),

("terms", "Terms and conditions", "By using this website you agree to these terms. It is free, and for personal, non-commercial use.", f"""
<h2>General information only</h2>
<p>We are not doctors, trainers or other health professionals. This website collects posts made by other people and summarises them. Nothing here is medical advice, a diagnosis or a treatment plan, and it doesn’t replace advice from someone who knows your health. Please read our <a href="health.html">health and safety</a> page.</p>
<h2>What the posts say</h2>
<p>Key points are our short summaries. We take care, but we can’t promise that a post, or our summary of it, is right, complete or up to date. Some posts are adverts or promote paid products, and some share personal beliefs. Being listed here isn’t a recommendation.</p>
<h2>Exercise</h2>
<p>You are responsible for choosing exercises that suit you and for doing them safely.</p>
<h2>Who owns what</h2>
<p>Our own words and the photo on our welcome page belong to us, so please ask before reusing them. Posts, quotes, names and brands credited to others belong to their owners. Their being listed here doesn’t mean they endorse this website. See <a href="copyright.html">copyright and credits</a>.</p>
<h2>Links</h2>
<p>We link to other websites but don’t control them, and we aren’t responsible for what they contain.</p>
<h2>Our responsibility to you</h2>
<p>The website is provided as it is, and may change or be unavailable at times. As far as the law allows, we aren’t responsible for loss that comes from using it. Nothing in these terms limits responsibility that can’t legally be limited, including for death or personal injury caused by negligence, or for fraud.</p>
<h2>Changes and law</h2>
<p>We may update these terms, and the date on this page shows when. They are governed by the law of England and Wales. If you live elsewhere in the UK, you keep the protections of your local law.</p>
<h2>Contact</h2>
<p>Use the {CONTACT}.</p>"""),

("health", "Health and safety", "We are not doctors. Use this website for ideas, and speak to a professional about your own health.", """
<h2>When to get help</h2>
<ul><li>Call 999 in an emergency, such as chest pain, severe breathlessness or signs of a stroke.</li>
<li>In the UK, use <a href="https://111.nhs.uk">NHS 111</a> for urgent advice when it isn’t an emergency.</li>
<li>If you’re struggling with your mental health, speak to your GP or NHS 111. In the UK and Ireland you can call Samaritans free on 116 123, day or night.</li>
<li>See your GP about symptoms that are new, getting worse or not going away.</li></ul>
<h2>Medicines and supplements</h2>
<p>Don’t start, stop or change a medicine because of something you read here. Check supplements and herbal remedies with a pharmacist first, especially if you take medicines, are pregnant or breastfeeding, or have a health condition. Keep iron tablets away from children, because they can be dangerous to them.</p>
<h2>Exercise and stretching</h2>
<ul><li>Start gently and build up slowly.</li>
<li>Stop if you feel pain, dizziness, chest discomfort or unusual breathlessness.</li>
<li>Ask your GP or a physio first if you have an injury, a health condition, are pregnant, or haven’t exercised for a long time.</li></ul>
<h2>Claims in posts</h2>
<p>Some posts describe spiritual, herbal or homeopathic ideas that don’t have good medical evidence behind them. We add a “Good to know” note where we think one is needed, but a post without a note hasn’t been medically checked. For reliable information, see the <a href="https://www.nhs.uk">NHS website</a>.</p>"""),

("security", "Security", "This website has no logins, no payments and no visitor database, so there is nothing of yours here to steal.", f"""
<h2>How it is protected</h2>
<ul><li>Every page is sent over an encrypted HTTPS connection.</li>
<li>The pages are plain files. No visitor information is stored behind them.</li>
<li>Your browser is told to load scripts, fonts and pictures only from this website, so there are no third-party trackers or plug-ins.</li>
<li>When you follow a link to another website, we ask your browser not to tell it which page you came from.</li></ul>
<h2>Watch out for fakes</h2>
<p>This website will never ask for your password, bank details or payment. If a page or message using our name does, don’t reply and don’t enter anything.</p>
<h2>Report a problem</h2>
<p>If you find a security problem, please tell us through the {CONTACT}. No website can promise to be perfectly secure, but we’ll look into it.</p>"""),

("accessibility", "Accessibility", "We want everyone to be able to use this website, on any device.", f"""
<h2>What we’ve done</h2>
<ul><li>Text can be enlarged in your browser, and pages adjust to phones and tablets.</li>
<li>Links, buttons and search can be used with a keyboard.</li>
<li>Pages have clear headings and a link to skip to the content.</li>
<li>Colours follow your device’s light or dark setting.</li>
<li>Pages can be read without scripts and printed.</li></ul>
<h2>Known limits</h2>
<p>We haven’t had a formal accessibility audit. Most pages link to videos and posts on other websites, which may not have captions or descriptions.</p>
<h2>Tell us</h2>
<p>If something is hard to use, let us know through the {CONTACT}.</p>"""),

("copyright", "Copyright and credits", "The posts listed here were made by other people. We name them and link to every original.", f"""
<h2>Posts</h2>
<p>We write short summaries in our own words, with at most one brief quote. The credit under each title shows who made the post. We don’t copy creators’ pictures or videos. Please visit the original to support them.</p>
<h2>Photos</h2>
<p>Photos beside posts are illustrations. They come from Wikimedia Commons, under open licences or in the public domain. Every photographer and licence is on the <a href="credits.html">photo credits</a> page. The photo on our welcome page may not be reused without permission.</p>
<h2>Typeface and icons</h2>
<p>The typeface is Libre Caslon Text, under the SIL Open Font License. Social media logos belong to their owners.</p>
<h2>Is something here yours?</h2>
<p>If you’d like a credit corrected or a post removed, use the {CONTACT}. Tell us the page and what you’d like changed, and we’ll look at it as soon as we can.</p>"""),
]
