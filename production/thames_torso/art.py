"""Pictures for Thames Torso Killer: the cast as open-pose puppet sheets (turned into SVG by trace.py) and the painted places."""
PAPER="isolated on a completely plain flat white background, nothing else in the picture, no frame, no text, no shadow on the ground"
LINE="bold black ink brush outlines with varying thick-and-thin line, flat muted colour fills, one simple shadow tone, few details, clean readable shapes. "
INK2="black ink brush outline with varying thick-and-thin line and tapered ends, flat muted watercolour wash fills with mottled edges, a strip left unpainted on the lit side, one shadow tone, few details. "
P=("Hand-drawn 2D editorial illustration for a historical animated documentary set in London in 1888, "+INK2+"Expressive weathered adult face with a long nose, sunken cheeks and heavy brows, clearly visible open eyes, serious, not cute, not a cartoon sitcom. One single full-body figure from hat to shoes, natural adult proportions with a small head, body turned to the right in three-quarter view, both arms stretched out straight sideways and slightly down, far away from the body, open empty hands with fingers visible, legs apart with a clear white gap between them, both shoes pointing to the right. ")
W=("Hand-painted watercolour and ink illustration for a historical animated documentary, London 1888, loose brush edges, "+LINE)
N="Hand-painted 2D gouache night illustration, London 1888, flat dark teal and black shapes with soft edges, visible brush texture, warm yellow light, no people, no text. "
S=(1024,1024)
A={
 'pc':(*S,P+"A Victorian London police constable: tall egg-shaped dome police helmet like a London bobby, high rounded dark navy felt dome with a small silver star badge on the front and only a tiny narrow rim, no peaked cap, thick brown moustache, long dark navy buttoned tunic with a leather belt, navy trousers, black boots, "+PAPER,None,1),
 'carp':(*S,P+"A Victorian carpenter of about forty: flat brown cloth cap, bushy ginger moustache, cream collarless shirt with sleeves rolled to the elbows, ochre waistcoat, dark brown corduroy trousers, worn boots, "+PAPER,None,2),
 'kil':(*S,P+"A sinister Victorian man: low black bowler hat, long charcoal grey overcoat to the knees with the collar turned up, dark trousers, black shoes, clean shaven gaunt pale face with shadowed eyes, "+PAPER,None,3),
 'boy':(*S,P+"A scrawny Victorian newspaper seller lad of about sixteen shouting with a wide open mouth: oversized grey flat cap, patched rust brown jacket, red neckerchief, short grey trousers, long socks, battered boots, "+PAPER,None,4),
 'navvy':(*S,P+"A broad-shouldered Victorian building labourer: battered green felt hat, black beard, red neckerchief, grey-blue shirt with sleeves rolled up, braces, mud-stained tan trousers tied below the knees with string, heavy boots, "+PAPER,None,5),
 'brick':(*S,P+"A wiry old Victorian bricklayer: flat grey cap, white stubble, dusty olive waistcoat over a white shirt with rolled sleeves, dark grey trousers, boots, "+PAPER,None,6),
 'insp':(*S,P+"A stout Victorian police inspector in plain clothes: brown bowler hat, large grey mutton-chop whiskers, brown tweed three-piece suit with a watch chain, brown trousers, polished shoes, worried face, "+PAPER,None,7),
 'gent':(*S,P+"A tall thin Victorian gentleman: tall black top hat, round spectacles, pointed grey beard, bottle green frock coat, grey striped trousers, black shoes, shocked face, "+PAPER,None,8),
 'wom':(*S,P+"A frightened Victorian working woman of about forty: small dark straw bonnet, brown hair, plum purple jacket bodice with narrow sleeves, long full slate blue skirt down to the ground, white apron, boots just visible, wide scared eyes, "+PAPER,None,9),
 'maid':(*S,P+"A Victorian housewife of about fifty: white cotton mob cap, grey hair, mustard yellow dress with long sleeves and a long full skirt down to the ground, teal shawl crossed on her chest, anxious face, "+PAPER,None,10),
 'row':(*S,P.replace('three-quarter view','full side profile view')+"A Victorian Thames waterman: dark blue peaked cap, white beard, thick navy knitted jersey, brown trousers, "+PAPER,None,11),
 'rip':(*S,P+"A mysterious Victorian gentleman villain: tall black top hat, short black shoulder cape over a long black coat, black trousers, pointed black shoes, thin moustache, "+PAPER,None,12),

 # hands that hold things
 'fist':(832,832,"Hand-drawn 2D editorial illustration, "+INK2+"One single adult man's hand seen from the side, closed in a fist gripping an invisible vertical stick, thumb wrapped over the fingers, short bare wrist pointing to the lower left, pale skin, "+PAPER,None,21),
 'pinch':(1024,736,"Hand-drawn 2D editorial illustration, "+INK2+"One single man's bare forearm with a rolled-up cream shirt sleeve at the elbow, reaching from the left edge to the right, the hand open with thumb and fingers about to pinch something, side view, pale skin, "+PAPER,None,22),
 # places by day, ink on paper
 'parl':(1408,832,W+"The Palace of Westminster and the tall clock tower Big Ben seen from across the river Thames, warm honey-coloured gothic stone, pale misty autumn sky left as empty paper, dark river bank wall below, no people, no boats, "+PAPER,None,31),
 'boat':(1280,640,W+"One small empty wooden Victorian rowing boat in exact side view, dark brown planks, no oars, no people, no water, "+PAPER,None,32),
 'scaff':(1216,896,W+"A grand red brick building half finished, wrapped in wooden pole scaffolding with plank platforms and ladders, a wooden crane with a rope on top, muddy ground with piles of bricks, no people, "+PAPER,None,33),
 'barrow':(960,640,W+"One old wooden Victorian wheelbarrow full of red bricks in exact side view, one wheel at the right end, two handles pointing to the left, no people, "+PAPER,None,34),
 'yard':(1216,1024,W+"New Scotland Yard, the Norman Shaw building in London: massive square Victorian building with granite base, red brick walls with horizontal white stone bands, round corner turrets with pointed domes, steep slate roof with dormers, very tall striped brick chimneys, slight view from below, no people, "+PAPER,None,35),
 'gate':(896,1024,W+"A grand Victorian stone archway entrance with black iron gates standing open, a round blue glass police lamp on an iron bracket above it, red brick wall with white stone bands on both sides, no people, "+PAPER,None,36),
 'tools':(896,736,W+"An open Victorian wooden carpenter's tool box with a handsaw, a claw hammer, a wooden plane and chisels sticking out, no people, "+PAPER,None,37),
 'bundle':(896,736,W+"One large lumpy oval bundle wrapped in old faded dark patterned cloth, tied with rough string crossed around it, lying on the ground, no people, "+PAPER,None,38),
 'cloth':(1024,736,W+"An old dark plum and black patterned piece of dress fabric spread open on the ground like an opened parcel, empty dark shadow in the middle, loose cut string around it, torn edges, no people, "+PAPER,None,39),
 'form':(768,1152,W+"An antique Victorian dressmaker's mannequin without head and without arms, only a cloth-covered torso on a turned wooden stand, faded plum patterned fabric draped around it, no people, "+PAPER,None,40),
 'found':(1344,1024,W+"Cross-section drawing of a Victorian building's underground foundations: brown earth layers, thick brick walls and three dark arched brick cellars side by side under the ground line, no people, "+PAPER,None,41),
 'doors':(1408,832,W+"A row of poor Victorian London terraced brick houses seen straight on, three wooden doors, sash windows with wooden shutters, a gas street lamp, chimneys, no people, "+PAPER,None,42),
 'news':(832,1024,W+"One Victorian newspaper front page lying flat seen straight on, cream paper, columns of tiny unreadable grey scribble lines, one engraving picture of a dark top-hatted figure in the middle, empty band at the top, "+PAPER,None,43),
 'desk':(1408,832,W+"A heavy Victorian police office desk seen from the front, with a green oil lamp, stacks of papers, an ink bottle and a black candlestick telephone, no people, "+PAPER,None,44),
 'lantern':(640,832,W+"One Victorian police bullseye lantern of black metal with a round glass lens facing right, wire handle on top, side view, no people, "+PAPER,None,45),
 # night places, full pictures
 'street':(1408,800,N+"A foggy narrow Victorian London street at night, wet cobblestones, tall brick houses on both sides, two glowing gas street lamps, thick teal fog in the middle.",None,51),
 'wall':(1408,800,N+"A big blank brick wall at the end of a Victorian alley at night, a wide pool of warm lamp light glowing on the empty wall, wet cobblestones in front, dark barrels at the side.",None,52),
 'site':(1408,800,N+"A Victorian building site at night by the river: unfinished huge brick building with scaffolding and one low dark open archway leading down into the cellars, muddy ground, moon behind clouds.",None,53),
 'vault':(1408,800,N.replace('warm yellow light, ','')+"Inside a long low underground brick cellar with round arches one behind the other, wet earth floor, almost black, faint brown light, empty.",None,54),
 'corner':(1408,800,N.replace('warm yellow light, ','')+"A dark corner of an underground brick vault, rough brick walls meeting, wet earth floor, a few broken planks, dim brown light, empty.",None,55),
 'alley':(1408,800,N+"An empty Whitechapel back street at night with three separate gas lamps in a row each making a round pool of yellow light on the cobblestones, crooked brick houses, deep fog.",None,56),
 'office':(1408,800,"Hand-painted 2D gouache illustration, flat shapes with soft edges, visible brush texture: a Victorian police office room by day, green walls, tall window with grey London light, wooden filing shelves, a big wall map, empty floor, no people, no text.",None,57),
}
