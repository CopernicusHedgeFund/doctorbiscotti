"""All page copy for doctorbiscotti.com. Edit text here, then run build.py."""

ALLERGEN_NOTE = ("Our made-without-nuts flavors are baked in a kitchen that also handles almonds, "
                 "so they may not be suitable for anyone with a tree nut allergy.")

FLAVORS = [
    {
        "slug": "almond-dark-chocolate", "rx": "Rx No. 1", "name": "Almond & Dark Chocolate", "color": "#A23B2A", "nutfree": False,
        "title": "Almond Dark Chocolate Biscotti | Doctor Biscotti",
        "h1": "Almond & Dark Chocolate Biscotti",
        "desc": "Twice-baked almond biscotti with toasted whole almonds and a dark chocolate-dipped base. Individually wrapped, 8 to a box. Launching spring 2027.",
        "short": "Toasted whole almonds, a hint of orange zest and a dark chocolate-dipped base.",
        "lede": "The classic, done properly: toasted whole almonds in a crisp, twice-baked cookie, with the flat side dipped in dark chocolate.",
        "body": """<h2>What it tastes like</h2>
<p>Toasted almond comes first, then a little orange zest and vanilla, then dark chocolate. It is crisp enough to dunk and holds together in a hot cup of coffee.</p>
<h2>How it’s made</h2>
<p>We shape the dough into logs and bake them once, slice them on the diagonal, then bake the slices a second time until they are dry all the way through. Once they cool, the base of each piece is dipped in tempered dark chocolate and each one is wrapped on its own.</p>
<h2>Allergens</h2>
<p>Contains wheat, eggs and tree nuts (almonds). The chocolate may contain milk and soy.</p>""",
        "facts": [("Flavor", "Almond, orange zest, dark chocolate"), ("Texture", "Crisp, made for dunking"), ("Pack", "8 individually wrapped biscotti per box"),
                  ("Contains", "Wheat, eggs, tree nuts (almonds)"), ("Availability", "Launching spring 2027")],
    },
    {
        "slug": "vanilla-orange-dark-chocolate", "rx": "Rx No. 2", "name": "Vanilla Orange & Dark Chocolate", "color": "#2F5D50", "nutfree": True,
        "title": "Vanilla Orange Dark Chocolate Biscotti | Doctor Biscotti",
        "h1": "Vanilla Orange & Dark Chocolate Biscotti",
        "desc": "Twice-baked vanilla orange biscotti with chocolate chips and a dark chocolate-dipped base, made without nuts. Individually wrapped. Launching spring 2027.",
        "short": "Orange zest, vanilla and mini chocolate chips, dipped in dark chocolate. Made without nuts.",
        "lede": "Bright orange zest and vanilla with mini chocolate chips and a dark chocolate-dipped base. Made without nuts.",
        "body": """<h2>What it tastes like</h2>
<p>Orange and chocolate are an old pairing, and they work well here. The zest keeps it bright, the vanilla rounds it out, and the chocolate shows up twice: in the chips and on the base.</p>
<h2>How it’s made</h2>
<p>Baked twice like all our biscotti: once as a log, then again as slices until fully crisp. The recipe has no almonds and no almond extract. The base of each piece is dipped in dark chocolate, and each one is individually wrapped.</p>
<h2>Allergens</h2>
<p>Contains wheat and eggs. The chocolate may contain milk and soy. """ + ALLERGEN_NOTE + """</p>""",
        "facts": [("Flavor", "Vanilla, orange zest, dark chocolate"), ("Texture", "Crisp, made for dunking"), ("Pack", "8 individually wrapped biscotti per box"),
                  ("Contains", "Wheat, eggs"), ("Made without", "Nuts and nut extracts"), ("Availability", "Launching spring 2027")],
    },
    {
        "slug": "classic-vanilla", "rx": "Rx No. 3", "name": "Classic Vanilla", "color": "#1F2A44", "nutfree": True,
        "title": "Classic Vanilla Biscotti (No Nuts) | Doctor Biscotti",
        "h1": "Classic Vanilla Biscotti",
        "desc": "Plain twice-baked vanilla biscotti with no nuts, no chocolate and no citrus. A simple dunking cookie, individually wrapped. Launching spring 2027.",
        "short": "Plain vanilla, no nuts, no chocolate, no citrus. The simplest one, and the best for dunking.",
        "lede": "A plain vanilla biscotti: no nuts, no chocolate, no citrus. It is the simplest of the three and the one built for dunking.",
        "body": """<h2>What it tastes like</h2>
<p>Vanilla, a little sweetness and a clean, dry crunch. With nothing else in the way, it takes on the flavor of whatever you dip it in: coffee, tea or hot chocolate.</p>
<h2>How it’s made</h2>
<p>The same two bakes as the others, with extra vanilla because it carries the whole flavor. No chocolate means nothing to melt, so this is the easiest of the three to ship and to keep in a desk drawer.</p>
<h2>Allergens</h2>
<p>Contains wheat and eggs. """ + ALLERGEN_NOTE + """</p>""",
        "facts": [("Flavor", "Vanilla"), ("Texture", "Crisp, made for dunking"), ("Pack", "8 individually wrapped biscotti per box"),
                  ("Contains", "Wheat, eggs"), ("Made without", "Nuts, chocolate and citrus"), ("Availability", "Launching spring 2027")],
    },
]

GUIDES = [
    {
        "slug": "what-is-biscotti", "h1": "What Is Biscotti?",
        "title": "What Is Biscotti? The Twice-Baked Cookie Explained",
        "desc": "Biscotti are crisp Italian cookies baked twice: once as a log, then again in slices. Here is where they come from and why they are so crunchy.",
        "answer": "Biscotti are crisp Italian cookies that are baked twice. The dough is baked as a log, sliced, then baked again until dry, which gives biscotti their hard crunch and long shelf life.",
        "body": """<h2>Where the name comes from</h2>
<p>“Biscotti” comes from the Latin <em>biscoctus</em>, meaning “twice cooked.” In Italy the word covers cookies in general. The almond cookie most Americans call biscotti is known there as <a href="/guides/biscotti-vs-cantucci/">cantucci</a>, and it comes from Prato, in Tuscany.</p>
<h2>Why biscotti are baked twice</h2>
<p>The first bake cooks the dough through as a long, flat log. The log is then sliced on the diagonal and the slices go back in the oven at a lower heat. That second bake drives out most of the moisture. Less moisture means a harder, crisper cookie that <a href="/guides/how-long-does-biscotti-last/">keeps far longer</a> than a soft one.</p>
<h2>What is in biscotti</h2>
<p>The basic recipe is flour, sugar, eggs and a leavener, plus flavorings. Almonds are the traditional addition. Modern versions use other nuts, chocolate, dried fruit, citrus zest, anise or vanilla, and many American recipes add butter or oil for a slightly more tender bite.</p>
<h2>Is it “biscotti” or “biscotto”?</h2>
<p>In Italian, <em>biscotto</em> is one cookie and <em>biscotti</em> is the plural. In American English, “biscotti” is used for both.</p>
<h2>How to eat them</h2>
<p>Biscotti are made to be dunked. Coffee is the usual partner in the US, and in Tuscany it is a sweet wine called vin santo. See <a href="/guides/how-to-eat-biscotti/">how to eat biscotti</a> for more ideas.</p>""",
    },
    {
        "slug": "biscotti-vs-cantucci", "h1": "Biscotti vs. Cantucci: What’s the Difference?",
        "title": "Biscotti vs. Cantucci: What Is the Difference?",
        "desc": "Cantucci are the original Tuscan almond cookies. Biscotti is the broader name used abroad. Here is how the two differ in recipe and tradition.",
        "answer": "Cantucci are the traditional twice-baked almond cookies from Tuscany. “Biscotti” is the name used outside Italy for the same style of cookie, in any flavor. All cantucci are biscotti, but not all biscotti are cantucci.",
        "body": """<h2>The quick comparison</h2>
<table class="facts"><thead><tr><th scope="col"></th><th scope="col">Cantucci</th><th scope="col">Biscotti (as sold in the US)</th></tr></thead><tbody>
<tr><th scope="row">Origin</th><td>Prato, Tuscany</td><td>Based on cantucci, adapted abroad</td></tr>
<tr><th scope="row">Flavor</th><td>Almond</td><td>Any: almond, chocolate, citrus, vanilla, anise</td></tr>
<tr><th scope="row">Fat</th><td>Traditionally no butter or oil</td><td>Often butter or oil</td></tr>
<tr><th scope="row">Texture</th><td>Very hard and dry</td><td>Crisp, sometimes a little more tender</td></tr>
<tr><th scope="row">Served with</th><td>Vin santo, a sweet wine</td><td>Coffee, tea, hot chocolate</td></tr>
</tbody></table>
<h2>What the words mean in Italy</h2>
<p>In Italian, <em>biscotti</em> simply means cookies of any kind. Ask for biscotti in a shop in Florence and you could be offered dozens of things. The twice-baked almond cookie has its own name: <em>cantucci</em>, or <em>cantuccini</em> for smaller ones.</p>
<h2>Why American biscotti are different</h2>
<p>Traditional cantucci have no added fat, which makes them very hard. That suits dipping in wine. American bakers often add butter or oil so the cookie can be eaten on its own, and they branched out into chocolate-dipped, fruit and nut-free versions.</p>
<h2>Where Doctor Biscotti fits</h2>
<p>Ours are American-style biscotti: twice-baked and crisp, with a little olive oil in the dough. <a href="/biscotti/almond-dark-chocolate/">Almond &amp; Dark Chocolate</a> is the closest to a cantuccio. <a href="/biscotti/classic-vanilla/">Classic Vanilla</a> is the furthest, with no almonds at all.</p>""",
    },
    {
        "slug": "how-to-eat-biscotti", "h1": "How to Eat Biscotti",
        "title": "How to Eat Biscotti: Dunking, Pairings and Ideas",
        "desc": "Biscotti are made to be dunked. Here is how to do it, what to dip them in, from coffee to vin santo, and other ways to serve them.",
        "answer": "Dunk it. Dip the end of the biscotti in a hot drink for a few seconds to soften it, then take a bite. Coffee is the classic choice, and tea, hot chocolate and sweet wine all work.",
        "body": """<h2>How to dunk biscotti</h2>
<ol><li>Hold the biscotti by one end.</li><li>Dip the other end into your drink for about 3 to 5 seconds.</li><li>Bite off the softened part and repeat.</li></ol>
<p>A longer soak makes it softer, but it can break off into the cup. A well-baked biscotti is dry enough to absorb liquid without falling apart right away.</p>
<h2>What to dip biscotti in</h2>
<ul><li><strong>Coffee:</strong> espresso, a cappuccino or a plain cup of drip coffee.</li>
<li><strong>Tea:</strong> black tea and chai stand up well to almond and vanilla.</li>
<li><strong>Hot chocolate:</strong> a good match for plain or orange biscotti.</li>
<li><strong>Vin santo:</strong> the Tuscan tradition. It is a sweet dessert wine, served in a small glass after dinner.</li>
<li><strong>Milk:</strong> the choice for kids.</li></ul>
<h2>Do you have to dunk them?</h2>
<p>No. Biscotti made with a little butter or oil are crisp but easy to bite, and many people eat them dry. Chocolate-dipped biscotti are often eaten that way, since a hot drink melts the chocolate.</p>
<h2>Other ways to serve biscotti</h2>
<ul><li>Next to ice cream, gelato or affogato.</li><li>Crumbled over yogurt or fruit.</li><li>On a dessert board with fruit and chocolate.</li><li>As a small gift alongside a bag of coffee.</li></ul>
<p>New to them? Start with <a href="/guides/what-is-biscotti/">what biscotti are</a>, or see <a href="/biscotti/">our three flavors</a>.</p>""",
    },
    {
        "slug": "how-long-does-biscotti-last", "h1": "How Long Does Biscotti Last?",
        "title": "How Long Does Biscotti Last? Storage and Shelf Life",
        "desc": "Homemade biscotti keep about 2 weeks in an airtight container and around 3 months frozen. Here is how to store them and tell when they are past it.",
        "answer": "Homemade biscotti usually stay fresh for about 2 weeks in an airtight container at room temperature, and around 3 months in the freezer. Packaged biscotti last longer: go by the best-by date on the box. Doctor Biscotti is made to stay fresh for months, because each piece is baked extra dry and sealed in its own wrapper.",
        "body": """<h2>Why biscotti keep so well</h2>
<p>The second bake dries the cookie out. With very little moisture left, biscotti go stale slowly and are far less prone to mold than soft cookies. See <a href="/guides/what-is-biscotti/">what biscotti are</a> for how the two bakes work.</p>
<h2>How to store biscotti</h2>
<ul><li><strong>Cool them completely</strong> before storing. Warm cookies give off moisture and turn soft.</li>
<li><strong>Use an airtight container</strong>, such as a tin or a jar with a tight lid.</li>
<li><strong>Keep them at room temperature</strong>, away from heat and sunlight. The fridge is not needed and can add moisture.</li>
<li><strong>Freeze for longer storage.</strong> Wrap well and thaw at room temperature.</li></ul>
<h2>What shortens shelf life</h2>
<p>Nuts and fats are the limit. The oils in almonds, butter and olive oil slowly turn rancid, which gives an off, stale taste. Chocolate-dipped biscotti should be kept below about 75°F, or the chocolate can soften and develop a pale bloom. Bloom is harmless, but it looks dull.</p>
<h2>How to tell biscotti have gone off</h2>
<ul><li>A soft or bendy texture means they have absorbed moisture.</li><li>A sharp, paint-like or bitter smell means the oils have turned.</li><li>Any visible mold means throw them out.</li></ul>
<h2>Can you re-crisp soft biscotti?</h2>
<p>Yes. Lay them on a baking sheet and warm them in a 300°F oven for 5 to 10 minutes, then let them cool fully.</p>
<h2>Individually wrapped biscotti</h2>
<p>Wrapping each piece keeps air and moisture out until the moment it is opened, which is why we wrap every Doctor Biscotti on its own.</p>
<h2>How long does Doctor Biscotti last?</h2>
<p>Doctor Biscotti is made to stay fresh for months, much longer than homemade. We bake each piece extra dry, then seal it in its own wrapper to keep air and moisture out. Every box will carry a best-by date, so go by that. Once a wrapper is open, eat that piece within a day or two for the best crunch.</p>""",
    },
    {
        "slug": "biscotti-without-nuts", "h1": "Biscotti Without Nuts: A Guide",
        "title": "Biscotti Without Nuts: What to Know and Look For",
        "desc": "Traditional biscotti contain almonds, but many are made without nuts. Here is what replaces them and what to check on the label if you have an allergy.",
        "answer": "Traditional biscotti contain almonds, but biscotti can be made without any nuts. Vanilla, citrus, chocolate and anise are the usual nut-free flavors. If you have a nut allergy, check the label for both the ingredients and how the product is made.",
        "body": """<h2>Do all biscotti have nuts?</h2>
<p>No. The original Tuscan cookie, <a href="/guides/biscotti-vs-cantucci/">cantucci</a>, is made with whole almonds. Outside Italy, bakers make plenty of versions with no nuts at all.</p>
<h2>Common flavors without nuts</h2>
<ul><li><strong>Vanilla:</strong> the plainest and most dunkable.</li><li><strong>Citrus:</strong> orange or lemon zest.</li><li><strong>Chocolate:</strong> cocoa in the dough, chips or a dipped base.</li><li><strong>Anise:</strong> a traditional Italian flavor, a little like licorice.</li><li><strong>Dried fruit:</strong> cranberry or cherry.</li></ul>
<h2>What to check if you have a nut allergy</h2>
<p>A recipe with no nuts is not the same as a product that is safe for a nut allergy. Look for three things:</p>
<ol><li><strong>The ingredient list.</strong> Watch for almond extract and almond flour as well as whole nuts.</li>
<li><strong>The “contains” statement</strong>, which lists major allergens in the recipe.</li>
<li><strong>Any “may contain” or shared-facility note.</strong> Many bakeries make nut and nut-free products on the same equipment. Chocolate is a common source of cross-contact too.</li></ol>
<p>If your allergy is serious, choose products made in a dedicated nut-free facility, and ask your doctor or allergist if you are unsure.</p>
<h2>Our made-without-nuts flavors</h2>
<p>Two of our three biscotti have no nuts or nut extracts in the recipe: <a href="/biscotti/vanilla-orange-dark-chocolate/">Vanilla Orange &amp; Dark Chocolate</a> and <a href="/biscotti/classic-vanilla/">Classic Vanilla</a>. """ + ALLERGEN_NOTE + """</p>""",
    },
    {
        "slug": "individually-wrapped-biscotti", "h1": "Individually Wrapped Biscotti: Why It Matters",
        "title": "Individually Wrapped Biscotti: Why It Matters",
        "desc": "Individually wrapped biscotti stay crisp longer and travel well. Here is why single-wrapped biscotti suit offices, coffee bars, gifts and lunch boxes.",
        "answer": "Individually wrapped biscotti are sealed one piece to a wrapper. Each piece stays crisp until it is opened, which makes them a good fit for offices, coffee bars, hotel rooms, gift baskets and anywhere a box will not be finished in one sitting.",
        "body": """<h2>Why wrap biscotti one at a time?</h2>
<p>Biscotti are crisp because they are dry. Once a box or bag is open, the cookies start taking on moisture from the air and slowly soften. A single-serve wrapper means only the piece you are eating has been opened. See <a href="/guides/how-long-does-biscotti-last/">how long biscotti last</a> for more on storage.</p>
<h2>Where individually wrapped biscotti make sense</h2>
<ul><li><strong>Offices and break rooms:</strong> one clean piece per person, next to the coffee machine.</li>
<li><strong>Coffee bars and cafés:</strong> easy to hand over with a drink, with no tongs or jars.</li>
<li><strong>Hotels and rentals:</strong> a welcome treat that keeps on the counter.</li>
<li><strong>Gifts and gift baskets:</strong> pieces stay intact and fresh in transit. See our <a href="/guides/biscotti-gift-ideas/">biscotti gift ideas</a>.</li>
<li><strong>Travel and lunch boxes:</strong> a wrapped biscotti survives a bag far better than a soft cookie.</li></ul>
<h2>What to look for on the box</h2>
<ol><li><strong>Pieces per box</strong>, so you can compare price per biscotti.</li>
<li><strong>The allergen statement.</strong> It should appear on the outer box, and ideally on each wrapper too, since wrapped pieces get separated from the box.</li>
<li><strong>A best-by date.</strong></li></ol>
<h2>How Doctor Biscotti is packed</h2>
<p>Every Doctor Biscotti is individually wrapped, 8 to a box, in <a href="/biscotti/">three flavors</a>. We plan to launch in spring 2027.</p>""",
    },
    {
        "slug": "biscotti-and-coffee", "h1": "Biscotti and Coffee: What Goes With What",
        "title": "Biscotti and Coffee: The Best Pairings by Flavor",
        "desc": "Biscotti and coffee are a classic pair. Here is which biscotti flavors go with espresso, drip coffee, cappuccino and lattes, plus tea and hot chocolate.",
        "answer": "Biscotti go with almost any coffee because they are dry, crisp and not too sweet. As a rule, match strong coffee with nutty or chocolate biscotti and milky coffee with plainer flavors such as vanilla.",
        "body": """<h2>Why biscotti and coffee work together</h2>
<p>A biscotti is <a href="/guides/what-is-biscotti/">baked twice</a>, so it is dry enough to soak up coffee without falling apart. The coffee softens the cookie and the cookie takes the edge off the coffee.</p>
<h2>Pairings by drink</h2>
<table class="facts"><thead><tr><th scope="col">Drink</th><th scope="col">Biscotti that suit it</th><th scope="col">Why</th></tr></thead><tbody>
<tr><th scope="row">Espresso</th><td>Almond, dark chocolate</td><td>Bold flavors stand up to a strong, short coffee</td></tr>
<tr><th scope="row">Drip or pour-over coffee</th><td>Almond, citrus, vanilla</td><td>A big cup gives plenty of room to dunk</td></tr>
<tr><th scope="row">Cappuccino or latte</th><td>Vanilla, chocolate-dipped</td><td>Milk is mild, so a simple or chocolate cookie works</td></tr>
<tr><th scope="row">Tea</th><td>Vanilla, orange or lemon</td><td>Citrus and vanilla suit black tea</td></tr>
<tr><th scope="row">Hot chocolate</th><td>Vanilla, orange</td><td>Plain cookie, rich drink</td></tr>
</tbody></table>
<h2>How to dunk without losing the end</h2>
<p>Dip about a third of the biscotti for two or three seconds, then eat that part straight away. More detail is in <a href="/guides/how-to-eat-biscotti/">how to eat biscotti</a>.</p>
<h2>Our three with coffee</h2>
<p><a href="/biscotti/almond-dark-chocolate/">Almond &amp; Dark Chocolate</a> is the one for espresso and black coffee. <a href="/biscotti/vanilla-orange-dark-chocolate/">Vanilla Orange &amp; Dark Chocolate</a> suits a latte or tea. <a href="/biscotti/classic-vanilla/">Classic Vanilla</a> is the plain dunker for any cup.</p>""",
    },
    {
        "slug": "biscotti-gift-ideas", "h1": "Biscotti Gift Ideas",
        "title": "Biscotti Gift Ideas: Boxes, Baskets and Pairings",
        "desc": "Biscotti make an easy gift because they travel well and keep. Here are biscotti gift ideas for coffee lovers, hosts, clients, teachers and the holidays.",
        "answer": "Biscotti make a good gift because they are sturdy, keep well and pair with coffee or tea. A box of biscotti with a bag of coffee or a mug is the simplest version, and it works for hosts, teachers, clients and holiday gifts.",
        "body": """<h2>Why biscotti work as a gift</h2>
<ul><li><strong>They travel well.</strong> Biscotti are hard and dry, so they survive shipping better than soft cookies.</li>
<li><strong>They keep.</strong> Nobody has to eat them the day they arrive. See <a href="/guides/how-long-does-biscotti-last/">how long biscotti last</a>.</li>
<li><strong>They suit most people.</strong> Not too sweet, and good with coffee, tea or hot chocolate.</li></ul>
<h2>Easy biscotti gift ideas</h2>
<ul><li><strong>For a coffee lover:</strong> a box of biscotti and a bag of good coffee beans.</li>
<li><strong>For a host:</strong> biscotti and a bottle of dessert wine. In Tuscany the traditional partner is vin santo.</li>
<li><strong>For a teacher or neighbor:</strong> a box of biscotti and a mug.</li>
<li><strong>For clients and staff:</strong> <a href="/guides/individually-wrapped-biscotti/">individually wrapped biscotti</a>, which can be shared around an office.</li>
<li><strong>For the holidays:</strong> a mix of flavors, such as almond, chocolate and vanilla. See our guide to <a href="/guides/christmas-biscotti-gifts/">Christmas biscotti gifts</a>.</li></ul>
<h2>Check before you give</h2>
<p>Ask about nut allergies first. Many biscotti contain almonds, and <a href="/guides/biscotti-without-nuts/">biscotti made without nuts</a> are often baked alongside ones that do.</p>
<h2>Doctor Biscotti as a gift</h2>
<p>Our <a href="/biscotti/">three flavors</a> come 8 to a box, each piece wrapped on its own. We plan to launch in spring 2027. Join the Doctor’s List below and we will email you when boxes are ready.</p>""",
    },
    {
        "slug": "christmas-biscotti-gifts", "h1": "Christmas Biscotti Gifts",
        "title": "Christmas Biscotti Gifts: Gift Boxes, Baskets and Holiday Flavors",
        "desc": "Christmas biscotti gifts that ship well and keep: gift boxes, baskets, bags and sets, the classic holiday biscotti flavors, and when to order.",
        "answer": "Biscotti are one of the easiest Christmas food gifts to give, because they are sturdy enough to ship, keep for weeks and go with coffee, tea or hot chocolate. A box or basket of two or three flavors, with something to drink alongside, covers most people on a holiday list.",
        "body": """<h2>Why biscotti make a good Christmas gift</h2>
<ul><li><strong>They survive the mail.</strong> Biscotti are baked twice, so they are dry and firm and arrive in one piece where soft cookies crumble.</li>
<li><strong>They keep through the season.</strong> A gift opened on Christmas morning is still good in January. See <a href="/guides/how-long-does-biscotti-last/">how long biscotti last</a>.</li>
<li><strong>They share easily.</strong> <a href="/guides/individually-wrapped-biscotti/">Individually wrapped biscotti</a> can go around an office, a classroom or a family table.</li>
<li><strong>They suit the weather.</strong> Biscotti are made for dunking in something hot. See <a href="/guides/biscotti-and-coffee/">biscotti and coffee</a>.</li></ul>
<h2>Biscotti gift box, basket, bag or set: which to choose</h2>
<ul><li><strong>Biscotti gift box:</strong> the simplest option, and the easiest to ship. Best for mailing to family, clients and anyone far away.</li>
<li><strong>Biscotti gift basket:</strong> biscotti plus a partner, such as coffee beans, tea, hot chocolate or a mug. Best for a host or a household.</li>
<li><strong>Biscotti gift bag:</strong> a few wrapped pieces tied in a small bag. Best for teachers, neighbors, coworkers and stocking stuffers.</li>
<li><strong>Biscotti gift set:</strong> two or three flavors together, so there is something for everyone in the house.</li></ul>
<h2>Christmas biscotti flavors</h2>
<p>The flavors people look for at the holidays are the ones that taste like the season:</p>
<ul><li><strong>Chocolate and almond:</strong> the classic, and the safest choice for a mixed group.</li>
<li><strong>Orange and dark chocolate:</strong> orange is a Christmas flavor in its own right.</li>
<li><strong>Vanilla:</strong> plain and gentle, good for children and for dunking.</li>
<li><strong>Cranberry and pistachio:</strong> red and green, a holiday favorite with home bakers.</li>
<li><strong>Peppermint and chocolate, or gingerbread spice:</strong> seasonal flavors that appear for a few weeks each winter.</li></ul>
<p>For more on dipped and drizzled styles, see <a href="/guides/chocolate-dipped-biscotti/">chocolate-dipped biscotti</a>.</p>
<h2>Who to give biscotti to</h2>
<ul><li><strong>Coffee and tea drinkers:</strong> the obvious match.</li>
<li><strong>Hosts:</strong> something to put out after dinner, or to keep for the morning after.</li>
<li><strong>Teachers, neighbors and mail carriers:</strong> a small gift that is not another mug.</li>
<li><strong>Clients and staff:</strong> wrapped pieces can sit in a break room for everyone.</li>
<li><strong>Family far away:</strong> one of the few baked gifts that ships well.</li></ul>
<h2>When to order and ship</h2>
<p>Order early in December if a gift has to travel. Carriers are slowest in the two weeks before Christmas, and biscotti lose nothing by arriving early because they keep. Check the best-by date on the box, and store them somewhere cool and dry until you give them.</p>
<h2>Check for nut allergies first</h2>
<p>Many biscotti contain almonds or pistachios. If you are not sure about the person you are buying for, choose <a href="/guides/biscotti-without-nuts/">biscotti made without nuts</a> and read the allergen statement on the label.</p>
<h2>Doctor Biscotti for Christmas</h2>
<p>Doctor Biscotti is not on sale yet. We plan to launch in spring 2027, in good time for next Christmas, with <a href="/biscotti/">three flavors</a>: almond and dark chocolate, vanilla orange and dark chocolate, and classic vanilla. Each box holds 8 pieces, every one wrapped on its own, in an apothecary-style box that looks like a gift before you wrap it. Join the Doctor’s List below and we will email you when gift boxes are ready. For gifts at other times of year, see our <a href="/guides/biscotti-gift-ideas/">biscotti gift ideas</a>.</p>""",
    },
    {
        "slug": "how-to-pronounce-biscotti", "h1": "How to Pronounce Biscotti",
        "title": "How to Pronounce Biscotti (and Biscotto)",
        "desc": "In American English, biscotti is pronounced bih-SKAH-tee. In Italian it is closer to bee-SKOHT-tee. Here is how to say biscotti, biscotto and cantucci.",
        "answer": "In American English, biscotti is pronounced “bih-SKAH-tee.” In Italian it is closer to “bee-SKOHT-tee,” with a longer double T. Both are understood.",
        "body": """<h2>Saying it in English and Italian</h2>
<table class="facts"><thead><tr><th scope="col">Word</th><th scope="col">How to say it</th><th scope="col">Meaning</th></tr></thead><tbody>
<tr><th scope="row">Biscotti (American English)</th><td>bih-SKAH-tee</td><td>One or more twice-baked cookies</td></tr>
<tr><th scope="row">Biscotti (Italian)</th><td>bee-SKOHT-tee</td><td>Cookies, plural</td></tr>
<tr><th scope="row">Biscotto (Italian)</th><td>bee-SKOHT-toh</td><td>One cookie</td></tr>
<tr><th scope="row">Cantucci (Italian)</th><td>kahn-TOO-chee</td><td>The Tuscan almond cookie</td></tr>
</tbody></table>
<h2>Is “biscottis” a word?</h2>
<p>In Italian, <em>biscotti</em> is already plural, so there is no “biscottis.” In American English people say “a biscotti” and “two biscotti,” and both are fine in everyday use.</p>
<h2>Where the word comes from</h2>
<p>It comes from the Latin <em>biscoctus</em>, “twice cooked.” Read more in <a href="/guides/what-is-biscotti/">what is biscotti</a> and <a href="/guides/biscotti-vs-cantucci/">biscotti vs. cantucci</a>.</p>""",
    },
    {
        "slug": "why-are-biscotti-so-hard", "h1": "Why Are Biscotti So Hard?",
        "title": "Why Are Biscotti So Hard? The Second Bake Explained",
        "desc": "Biscotti are hard on purpose. The second bake dries them out so they can be dunked and keep for weeks. Here is why, and how to soften one if you need to.",
        "answer": "Biscotti are hard because they are baked twice. The second bake dries the slices almost completely, which makes them crunchy, sturdy enough to dunk and slow to go stale.",
        "body": """<h2>The second bake</h2>
<p>Biscotti dough is first baked as a log. The log is sliced and the slices are baked again at a lower heat until they are dry. That is <a href="/guides/what-is-biscotti/">what makes a cookie a biscotti</a>.</p>
<h2>Why some biscotti are harder than others</h2>
<ul><li><strong>Fat.</strong> Traditional Tuscan recipes use no butter or oil, so they are the hardest. Many American recipes add a little fat for a more tender crunch.</li>
<li><strong>Thickness.</strong> Thicker slices take more effort to bite.</li>
<li><strong>Time in the oven.</strong> A longer second bake gives a drier, harder cookie.</li></ul>
<h2>Hard is the point</h2>
<p>A soft cookie falls apart in coffee. A biscotti holds together, soaks up the drink and softens just enough. The dryness is also why biscotti <a href="/guides/how-long-does-biscotti-last/">keep for so long</a>.</p>
<h2>How to soften a biscotti</h2>
<ol><li><strong>Dunk it.</strong> Two or three seconds in coffee, tea or milk. See <a href="/guides/how-to-eat-biscotti/">how to eat biscotti</a>.</li>
<li><strong>Let it sit with the drink.</strong> Rest the biscotti across the top of a hot cup for a minute and the steam softens it slightly.</li>
<li><strong>Break it up.</strong> Crumble it over ice cream or yogurt.</li></ol>""",
    },
    {
        "slug": "chocolate-dipped-biscotti", "h1": "Chocolate-Dipped Biscotti: A Guide",
        "title": "Chocolate-Dipped Biscotti: How They’re Made and Stored",
        "desc": "Chocolate-dipped biscotti have one side coated in chocolate after the second bake. Here is how they are made, which chocolate is used and how to store them.",
        "answer": "Chocolate-dipped biscotti are twice-baked cookies with one side or one end coated in chocolate after baking. The chocolate adds richness without making the cookie soft, as long as the biscotti are kept cool and dry.",
        "body": """<h2>How biscotti are dipped</h2>
<p>The cookies are baked twice and cooled completely. Then the flat base, or one end, is dipped in melted chocolate and left to set. Dipping the base keeps your fingers clean and leaves the top of the cookie crisp.</p>
<h2>Dark, milk or white chocolate?</h2>
<ul><li><strong>Dark chocolate</strong> is the most common. It is less sweet and goes well with almond, orange and coffee.</li>
<li><strong>Milk chocolate</strong> is sweeter and softer.</li>
<li><strong>White chocolate</strong> is usually paired with cranberry, lemon or pistachio.</li></ul>
<h2>Why tempering matters</h2>
<p>Good dipped biscotti use tempered chocolate, which is chocolate melted and cooled in a controlled way. Tempered chocolate sets firm with a clean snap and does not melt the moment you pick it up.</p>
<h2>How to store chocolate-dipped biscotti</h2>
<p>Keep them somewhere cool and dry, away from sunlight. Warmth can cause pale streaks on the chocolate, known as bloom. Bloom changes the look and texture but the cookie is still safe to eat. General storage advice is in <a href="/guides/how-long-does-biscotti-last/">how long biscotti last</a>.</p>
<h2>Allergens to check</h2>
<p>Chocolate often contains milk and soy, including many dark chocolates, and it can carry traces of nuts. Read the label if that matters to you.</p>
<h2>Our chocolate-dipped flavors</h2>
<p>Two Doctor Biscotti flavors have a dark chocolate-dipped base: <a href="/biscotti/almond-dark-chocolate/">Almond &amp; Dark Chocolate</a> and <a href="/biscotti/vanilla-orange-dark-chocolate/">Vanilla Orange &amp; Dark Chocolate</a>. <a href="/biscotti/classic-vanilla/">Classic Vanilla</a> has no chocolate.</p>""",
    },
]

FAQS = [
    ("When does Doctor Biscotti launch?",
     "<p>We plan to launch in spring 2027. People on <a href=\"/#list\">the Doctor’s List</a> will be the first to hear and the first able to order.</p>",
     "We plan to launch in spring 2027. People on the Doctor's List, our free email waitlist, will be the first to hear and the first able to order."),
    ("What is the Doctor’s List?",
     "<p>It is our free email waitlist. Join it and we will email you when the first batch is ready, with a launch-day discount. We will not email you about anything else, and you can unsubscribe at any time.</p>",
     "It is our free email waitlist. Join it and we will email you when the first batch is ready, with a launch-day discount. We will not email you about anything else, and you can unsubscribe at any time."),
    ("What flavors will there be?",
     "<p>Three to start: <a href=\"/biscotti/almond-dark-chocolate/\">Almond &amp; Dark Chocolate</a>, <a href=\"/biscotti/vanilla-orange-dark-chocolate/\">Vanilla Orange &amp; Dark Chocolate</a> and <a href=\"/biscotti/classic-vanilla/\">Classic Vanilla</a>.</p>",
     "Three to start: Almond & Dark Chocolate, Vanilla Orange & Dark Chocolate, and Classic Vanilla."),
    ("Are the biscotti individually wrapped?",
     "<p>Yes. Every piece is wrapped on its own, and they come 8 to a box. That keeps each one crisp until you open it and makes them easy to carry or share.</p>",
     "Yes. Every piece is wrapped on its own, and they come 8 to a box. That keeps each one crisp until you open it and makes them easy to carry or share."),
    ("Are any of the flavors made without nuts?",
     "<p>Yes, two of them. Vanilla Orange &amp; Dark Chocolate and Classic Vanilla have no nuts or nut extracts in the recipe. " + ALLERGEN_NOTE + " Almond &amp; Dark Chocolate contains almonds.</p>",
     "Yes, two of them. Vanilla Orange & Dark Chocolate and Classic Vanilla have no nuts or nut extracts in the recipe. " + ALLERGEN_NOTE + " Almond & Dark Chocolate contains almonds."),
    ("What allergens are in Doctor Biscotti?",
     "<p>All three flavors contain wheat and eggs. Almond &amp; Dark Chocolate also contains tree nuts (almonds). The dark chocolate may contain milk and soy. Final allergen statements will be printed on every box.</p>",
     "All three flavors contain wheat and eggs. Almond & Dark Chocolate also contains tree nuts (almonds). The dark chocolate may contain milk and soy. Final allergen statements will be printed on every box."),
    ("Where will you ship?",
     "<p>We plan to ship within the United States at launch. If you are elsewhere, join the list anyway so we know where the interest is.</p>",
     "We plan to ship within the United States at launch."),
    ("Why is it called Doctor Biscotti?",
     "<p>The company is named for the founder’s father, a physician who loved biscotti. The coffee shop where he bought them called him Doctor Biscotti for fun. You can read more in <a href=\"/our-story/\">our story</a>. The name is a tribute. Doctor Biscotti is a cookie, not a medical product, and we make no health claims about it.</p>",
     "The company is named for the founder's father, a physician who loved biscotti. The coffee shop where he bought them called him Doctor Biscotti for fun. The name is a tribute. Doctor Biscotti is a cookie, not a medical product, and makes no health claims."),
    ("Where is Doctor Biscotti based?",
     "<p>Vail, Colorado.</p>", "Vail, Colorado."),
    ("Do you sell wholesale or do corporate gifts?",
     "<p>We plan to. If you run a café, shop or hotel, or want gift boxes for a team or clients, email <a href=\"mailto:hello@doctorbiscotti.com\">hello@doctorbiscotti.com</a>.</p>",
     "We plan to. Cafes, shops, hotels and companies interested in gift boxes can email hello@doctorbiscotti.com."),
]

PAGES = {
    "home": {
        "title": "Doctor Biscotti™: Individually Wrapped Small-Batch Biscotti",
        "desc": "Twice-baked biscotti from Vail, Colorado, in three flavors, each piece individually wrapped. Launching spring 2027. Join the Doctor’s List for first access.",
        "body": """<section class="hero">
<p class="eyebrow">Coming spring 2027 · Vail, Colorado</p>
<h1>Small-batch biscotti, twice-baked and individually wrapped</h1>
<p class="lede">Doctor Biscotti™ is three crisp, dunkable biscotti made with organic flour, cane sugar and eggs. Two are made without nuts. All of them are named for my dad.</p>
{{SIGNUP_TOP}}
</section>
<section aria-labelledby="flavors-h">
<h2 id="flavors-h">Three biscotti flavors to start</h2>
<div class="flavors">{{BOXES}}</div>
<p><a href="/biscotti/">Compare all three biscotti</a></p>
</section>
<section aria-labelledby="why-h">
<h2 id="why-h">What makes it Doctor Biscotti</h2>
<div class="grid4">
<div><h3>Twice-baked, properly</h3><p>Baked as a log, sliced, then baked again until crisp all the way through. That is what <a href="/guides/what-is-biscotti/">makes it biscotti</a>.</p></div>
<div><h3>Individually wrapped</h3><p>Every piece is sealed on its own, 8 to a box, so the last one is as crisp as the first.</p></div>
<div><h3>Simple ingredients</h3><p>Organic flour, cane sugar and eggs, real vanilla and olive oil. No artificial flavors.</p></div>
<div><h3>Two made without nuts</h3><p>Vanilla Orange and Classic Vanilla have no nuts in the recipe. <a href="/guides/biscotti-without-nuts/">What that means</a>.</p></div>
</div>
</section>
<section class="story-teaser" aria-labelledby="story-h">
{{FACE}}<h2 id="story-h">Named for my dad</h2>
<p>My father, Dr. Phil McKinley, was a physician and captain of the Penn crew. He loved biscotti, and his coffee shop called him Doctor Biscotti for fun.</p>
<p><a href="/our-story/">Read our story</a></p>
</section>
<section aria-labelledby="guides-h">
<h2 id="guides-h">Biscotti questions, answered</h2>
<ul class="guide-links">{{GUIDES}}</ul>
</section>
{{SIGNUP_BOTTOM}}""",
    },
    "biscotti": {
        "title": "Our Biscotti: Three Twice-Baked Flavors | Doctor Biscotti",
        "desc": "Almond & Dark Chocolate, Vanilla Orange & Dark Chocolate and Classic Vanilla. Three twice-baked biscotti, individually wrapped, launching spring 2027.",
        "body": """<article><h1>Our Biscotti: Three Twice-Baked Flavors</h1>
<p class="lede">Three twice-baked biscotti, each piece individually wrapped and packed 8 to a box. Two are dipped in dark chocolate, and two are made without nuts.</p>
<div class="flavors">{{CARDS}}</div>
<h2>Which biscotti is which</h2>
<table class="facts"><thead><tr><th scope="col">Flavor</th><th scope="col">Nuts in recipe</th><th scope="col">Chocolate</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><th scope="row">Rx No. 1 Almond &amp; Dark Chocolate</th><td>Yes, almonds</td><td>Dipped base</td><td>The classic</td></tr>
<tr><th scope="row">Rx No. 2 Vanilla Orange &amp; Dark Chocolate</th><td>No</td><td>Chips and dipped base</td><td>Chocolate and citrus fans</td></tr>
<tr><th scope="row">Rx No. 3 Classic Vanilla</th><td>No</td><td>None</td><td>Dunking</td></tr>
</tbody></table>
<p>New to biscotti? Read <a href="/guides/what-is-biscotti/">what biscotti are</a> and <a href="/guides/how-to-eat-biscotti/">how to eat them</a>.</p></article>""",
    },
    "story": {
        "title": "Our Story: Why It’s Called Doctor Biscotti",
        "desc": "Doctor Biscotti is a small biscotti company from Vail, Colorado, named for the founder’s father, Dr. Phil McKinley, a physician and Penn crew captain.",
        "body": """<article><h1>Our Story</h1>
<figure class="story-fig">{{FACE}}<figcaption>Dr. Phil McKinley, the original Doctor Biscotti</figcaption></figure>
<p class="lede">Doctor Biscotti is named for my dad.</p>
<p>My father, Dr. Phil McKinley, was a physician. Before that he rowed at the University of Pennsylvania, where he was captain of the crew in 1968. To a lot of people he was simply “the doctor.” He loved biscotti, and the coffee shop where he went to buy his biscotti always called him Doctor Biscotti for fun!</p>
<p>I wanted to build something with his name on it that people would enjoy every day. A good biscotti with a cup of coffee is a pleasure in life. We hope you will enjoy them too!</p>
<h2>What we’re making</h2>
<p>Three <a href="/biscotti/">twice-baked biscotti</a>, made in small batches with organic flour, cane sugar and eggs. Each piece is individually wrapped so it stays crisp. Two of the three are made without nuts.</p>
<h2>About the name</h2>
<p>The apothecary look and the “Rx” numbers on our boxes are a nod to him and nothing more. Doctor Biscotti is a cookie. It is not a medical product and we make no health claims about it, except that it is delicious and may improve your day!</p>
<h2>Where we are</h2>
<p>We are based in Vail, Colorado, and plan to launch in spring 2027.</p>
<p class="sig">Ward McKinley, founder</p></article>""",
    },
    "faq": {
        "title": "Doctor Biscotti FAQ: Launch, Flavors, Allergens",
        "desc": "Answers about Doctor Biscotti: when we launch, the three flavors, which are made without nuts, allergens, shipping and why it is called Doctor Biscotti.",
    },
    "guides": {
        "title": "Biscotti Guides: What It Is, How to Eat and Store It",
        "desc": "Plain-English biscotti guides: what biscotti are, how to eat and store them, coffee pairings, gift ideas, chocolate-dipped and nut-free biscotti.",
    },
    "privacy": {
        "title": "Privacy Policy | Doctor Biscotti",
        "desc": "How Doctor Biscotti handles the email address you give us when you join the Doctor’s List.",
        "body": """<article><h1>Privacy Policy</h1>
<p class="fine">Last updated December 1, 2026.</p>
<h2>What we collect</h2>
<p>If you join the Doctor’s List, we collect the email address you enter, the date and time, and which page you signed up from. We do not ask for anything else.</p>
<h2>How we use it</h2>
<p>We use your email address only to tell you about the Doctor Biscotti launch and, after launch, about our products. We do not sell, rent or share your email address with anyone for their own marketing.</p>
<h2>Unsubscribing and deletion</h2>
<p>Every email we send has an unsubscribe link. You can also ask us to delete your address at any time by emailing <a href="mailto:hello@doctorbiscotti.com">hello@doctorbiscotti.com</a>.</p>
<h2>Cookies and tracking</h2>
<p>This site does not use advertising cookies. Our web host keeps standard server logs, such as IP address and pages visited, to keep the site secure and running.</p>
<p>We count page visits so we know how the site is doing. The count uses no cookies and does not store your IP address.</p>
<h2>Contact</h2>
<p>Questions: <a href="mailto:hello@doctorbiscotti.com">hello@doctorbiscotti.com</a>.</p></article>""",
    },
}
