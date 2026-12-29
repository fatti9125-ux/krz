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

# ==== second version: the same people, painted in natural poses (Paris Wolves way) ====
INK3="black ink brush outline with varying thick-and-thin line and tapered ends, flat muted watercolour wash fills with mottled edges, a strip left unpainted on the lit side, one shadow tone, few details. "
MAN="Hand-drawn 2D editorial illustration for a historical animated documentary set in London in 1888, "+INK3+"Expressive weathered adult faces with long noses and heavy brows, not cute. "
OBJ="Hand-drawn 2D editorial illustration for a historical animated documentary, "+INK3+"No people, no faces. "
def same(who): return "Redraw exactly the same "+who+": same face, same clothes, same colours, same hand-drawn ink and watercolour style. Exactly two arms and two hands with natural elbows and five fingers. New pose: "
E3=", full body from hat to shoes, "+PAPER
CUT3=", "+PAPER
A.update({
 'sal':(768,1088,same("Victorian police constable")+"he stands straight at attention in three-quarter view and salutes: the flat right hand touches the rim of his helmet, the right elbow points out to the side, the left arm hangs straight down along his body"+E3,'pc',201),
 'report':(832,1088,same("Victorian police constable")+"he stands and reports excitedly, mouth open, one arm stretched forward to the right pointing with the index finger, the other arm hangs relaxed at his side"+E3,'pc',202),
 'ripst':(832,1088,same("Victorian gentleman villain in a top hat")+"he stands calmly in three-quarter view, both hands folded on top of a black walking cane that stands on the ground in front of him, elbows slightly bent, hat pulled low over his eyes"+E3,'rip',203),
 'gentpt':(896,1088,same("Victorian gentleman in a green coat")+"he looks up admiringly to the right and points up to the right with one stretched arm, his other hand rests on his hip"+E3,'gent',204),
 'gentread':(832,1088,same("Victorian gentleman in a green coat")+"he holds a wide open newspaper with both hands in front of his chest, elbows bent close to his body, staring at the paper with a shocked open mouth"+E3,'gent',205),
 'hamm':(896,1088,same("bearded labourer in a green hat")+"side view facing right: he swings a hammer, his right hand lifts a hammer high above his shoulder with bent elbow, his left hand is stretched forward holding a long iron spike, legs apart"+E3,'navvy',206),
 'layer':(960,960,same("old bricklayer with a grey cap")+"side view facing right: he kneels on one knee at a low unfinished red brick wall that stands at the right side, his right hand spreads mortar on top of the wall with a pointed trowel, his left hand holds one red brick"+E3,'brick',207),
 'rower':(1216,832,same("old waterman with a blue cap and white beard")+"exact side view facing right: he sits in the middle of a small dark brown wooden rowing boat and rows, body leaning forward, both arms stretched forward side by side, both hands gripping the handle of one long wooden oar that goes over the side of the boat and down to the lower left, the whole boat is visible, no water, "+PAPER,'row',208),
 'seek':(896,1088,same("carpenter with ginger moustache and brown cap")+"he stands puzzled in three-quarter view, holding up one lit candle in a small iron dish in one hand in front of him, the other hand scratches the back of his head under the cap, elbow bent"+E3,'carp',209),
 'think':(832,1088,same("carpenter with ginger moustache and brown cap")+"he stands and looks down at the ground on the right side with a doubtful face, both hands on his hips, elbows out"+E3,'carp',210),
 'recoil':(896,1088,same("carpenter with ginger moustache and brown cap")+"he staggers backwards to the left in horror, mouth wide open, eyes wide open, both hands raised in front of his chest with open palms facing right, one foot stepping back, no candle"+E3,'carp',211),
 'smell':(1088,960,same("carpenter with ginger moustache and brown cap")+"close-up portrait from the chest up, facing right, he holds one lit candle in a small iron dish in one hand in front of his chest and sniffs the air suspiciously with raised eyebrows"+CUT3,'carp',212),
 'worry':(832,1088,same("stout inspector with grey whiskers and brown bowler hat")+"he stands thinking and very worried, one hand holds his chin, the other arm lies across his belly supporting the elbow"+E3,'insp',213),
 'atdesk':(1216,960,same("stout inspector with grey whiskers and brown bowler hat")+"he sits behind a big dark wooden Victorian desk seen from the front, a green oil lamp and papers on the desk, he leans forward with both forearms and hands resting on the desk top and listens with wide shocked eyes, "+PAPER,'insp',214),
 'crier':(832,1088,same("newspaper seller with a grey flat cap and red neckerchief")+"he shouts with a wide open mouth, one arm raised high waving one folded newspaper in his hand, a thick bundle of newspapers held under the other arm"+E3,'boy',215),
 'womlamp':(768,1088,same("Victorian working woman with dark bonnet and white apron")+"she stands shivering and looks nervously over her shoulder, both arms folded tightly across her chest"+E3,'wom',216),
 'maidlamp':(768,1088,same("old woman with white cap and teal shawl")+"she stands and holds her shawl closed at the neck with one hand, the other hand carries a small wicker basket hanging down at her side"+E3,'maid',217),
 'whisper':(1088,960,MAN+"Two frightened Victorian Londoners with their heads close together, waist-up: a woman in a small dark bonnet and plum jacket whispers behind her raised hand into the ear of a gentleman with a black top hat, grey pointed beard and green coat, his eyes wide open, his hand on his chest, "+PAPER,None,218),
 'rags':(832,1088,same("old bricklayer with a grey cap")+"side view facing right: he throws away a dirty crumpled rag, one arm stretched forward to the right at chest height with open hand and one grey rag flying off the hand, the other hand holds a bucket hanging down"+E3,'brick',219),
 'untie':(1152,832,MAN+"Close-up seen from above: two male hands with rolled-up cream shirt sleeves coming in from the lower left and lower right corners, their fingers untie the rough string knot on top of a large lumpy bundle wrapped in dark plum patterned old cloth, "+PAPER,None,220),
 'dark':(832,1088,same("man with bowler hat and long grey coat")+"he stands in three-quarter view and looks back at us over his shoulder with a cold stare, both hands deep in his coat pockets, collar turned up"+E3,'kil',221),
 'candle':(832,832,MAN+"Close-up of one male hand and forearm with a rolled-up cream sleeve reaching in from the left edge, holding a small black iron candle dish by its ring with one lit cream candle standing in it, small yellow flame, "+PAPER,None,222),
 'stairs':(1408,800,N.replace('warm yellow light, ','')+"Looking down an old stone staircase that leads into a dark brick cellar below a building site, one round arch at the bottom, a little lamp light from above on the first steps, empty.",None,223),
 'riverbank':(1408,800,W+"Muddy bank of the river Thames in London at low tide: brown mud, wooden posts, puddles, thin grass, far away chimneys, wide low drawing, no people, "+PAPER,None,224),
})
S2="Keep exactly the same drawing style, same person, same face, same clothes, same colours, same size, same place in the picture, plain flat white background. Exactly two arms and two hands with natural elbows. Change only this: "
A.update({k+'_b':(*A[k][:2],S2+t+".",k,240+i) for i,(k,t) in enumerate(dict(
 gentpt="he now shades his eyes with one flat hand at the brim of his hat, the other hand still on his hip, looking up",
 hamm="the hammer has come down: his right arm is stretched forward and down and the hammer head hits the top end of the iron spike in his left hand",
 layer="he now sets the red brick down on top of the wall with his left hand, the trowel rests lowered in his right hand",
 rower="he has pulled the oar: his body leans far backwards, both elbows are bent and both hands hold the oar handle close to his chest",
 seek="he now holds the candle out further to the right and looks down to the right, the other hand rests on his knee, body bent forward a little",
 think="he shrugs: both shoulders up, both forearms turned outwards at waist height with open empty palms facing up, eyebrows raised",
 smell="he now pinches his nose shut with the thumb and finger of his free hand in disgust, eyes narrowed, the other hand still holds the candle",
 worry="he now takes the bowler hat off with one hand and wipes his forehead with the back of the other hand",
 atdesk="he now throws both hands up beside his head in horror, elbows on the desk, mouth open",
 crier="his raised arm now stretches the newspaper forward to the right at shoulder height, mouth still wide open",
 womlamp="she now presses one hand on her mouth in fear, the other arm still across her chest",
 whisper="the woman has lowered her hand, both look straight at us with shocked faces, the gentleman holds his hand over his open mouth",
 untie="the string is gone, both hands pull the cloth apart to the left and right, the open bundle shows only a deep black dark hole, nothing inside",
 report="he now points back over his own shoulder with his thumb, the other arm still at his side").items())})
CLEAN="Redraw this rough cut-out figure as a finished hand-drawn 2D editorial illustration, "+INK3+"Keep exactly the same head and face, exactly the same pose, same size, same position of every arm, leg and foot, same direction. Plain flat white background, no ground, no shadow. Cloth folds, real hands with fingers. It is "
for k,(t,s) in dict(ms=("a Victorian London police constable walking: dark navy buttoned tunic with leather belt, navy trousers, black boots.",301),
 mw=("a man in 1888 walking and carrying a big heavy bundle wrapped in dark plum cloth and tied with string in both arms: long charcoal grey overcoat, dark trousers, black shoes.",302),
 ww=("a strong Victorian labourer walking and pushing, both arms stretched down in front of him, hands closed in fists: a plain blue-grey work shirt hanging loose over the hips like a smock, nothing over it, no braces, no belt, tan trousers, heavy boots, legs exactly as in the picture.",311),
 lg=("a Victorian carpenter walking carefully with one lit candle in his front hand: cream shirt with rolled sleeves and bare forearms, ochre waistcoat, dark brown trousers, worn boots, small yellow candle flame.",304),
 mr=("a terrified Victorian gentleman running: bottle green frock coat, grey trousers, black shoes.",305),
 mc=("a terrified Victorian working woman running: plum purple jacket, long slate blue skirt, black boots.",306)).items():
    for i in range(8): A[f'{k}{i}']=(640,640,CLEAN+t,f'guide/{k}{i}',s)
CREF=dict(ms='pc',mw='kil',ww='navvy',lg='carp',mr='gent',mc='wom')
for k,t in dict(ms="",mw="",ww="",lg="",mr=" His mouth is open in fear.",mc=" Her mouth is open in fear.").items():
    A['hd_'+k]=(512,512,"Close-up of only the head of exactly the same person with exactly the same hat, hair and face, same hand-drawn ink and watercolour style, turned to an exact side profile facing right, nose pointing to the right, neutral level pose, the neck ends in a clean cut just below the chin, no shoulders, no body, no collar, "+PAPER+"."+t,CREF[k],320)
_F=list(A)[list(A).index('sal'):]
A.update({k:(int(A[k][0]*.80)//16*16,int(A[k][1]*.80)//16*16,*A[k][2:]) for k in _F if not (k[:2] in('ms','mw','ww','lg','mr','mc') and k[2:].isdigit() or k[:3]=='hd_')})
A['form_b']=(*[v//16*16 for v in A['form'][:2]],"Keep exactly the same drawing style, same dressmaker's mannequin, same stand, same size, same place in the picture, plain flat white background. Change only this: the torso is now tightly wrapped all around in one long piece of old dark plum patterned dress cloth with torn edges, tied with rough string.",'form',260)
# ---- second tries: a hammer that grew a spike, a stray tray, a third arm
def _re(k,t): A[k]=(*A[k][:2],t,*A[k][3:])
_re('hamm',same("bearded labourer in a green hat")+"side view facing right: he works with one long-handled sledgehammer held in both hands, both hands grip the wooden handle in front of his chest, elbows bent, the heavy iron hammer head is raised above his right shoulder behind his head, legs apart, there is only one tool"+E3)
_re('hamm_b',S2+"the blow has landed: his body bends forward, both arms are stretched forward and down to the right, both hands still hold the long wooden handle and the iron hammer head is low in front of his knees at the right.")
_re('smell',same("carpenter with ginger moustache and brown cap")+"close-up portrait from the chest up, facing right, his right hand holds up one lit candle in a small iron dish in front of his chest, his other arm hangs down out of the picture so that only one hand is visible, he sniffs the air suspiciously with raised eyebrows"+CUT3)
_re('smell_b',S2+"he raises his other hand and pinches his nose shut with thumb and finger in disgust, eyes narrowed, the first hand still holds the candle.")
A['crier']=(*A['crier'][:2],same("newspaper seller with a grey flat cap and red neckerchief")+"he shouts with a wide open mouth, his right arm is raised high and waves one folded newspaper, his left arm is bent and presses a bundle of newspapers against his chest. He has only these two arms, two hands in total"+E3,'boy',415)
_re('crier_b',S2+"his raised arm has come down and now stretches the newspaper forward at shoulder height to offer it, the other arm still presses the bundle against his chest, mouth still open.")
A['untie']=(*A['untie'][:2],MAN+"Close-up from above, seen through the eyes of one man: a large lumpy round bundle wrapped in dark plum patterned old cloth lies in front of him. Exactly two hands: his left hand with rolled-up cream shirt sleeve comes in from the lower left corner, his right hand with rolled-up cream sleeve comes in from the lower right corner, together they pull at the rough string knot on top. No third hand, nobody else, the upper half of the picture is empty, "+PAPER,None,520)
_hb=same("bearded labourer in a green hat")+"side view facing right: the end of a sledgehammer blow. He bends his knees and leans forward a little, both arms are stretched down in front of him, BOTH hands are closed around the same wooden handle close together at waist height, the handle points forward and down to the right, the big iron hammer head rests on the ground in front of his boots. One single tool, two hands on it"+E3
A['hamm_c']=(832,864,_hb,'hamm',431);A['hamm_d']=(832,864,_hb,'navvy',432)
_sb=same("carpenter with ginger moustache and brown cap")+"close-up portrait from the waist up, facing right: with one hand he pinches his own nose shut between thumb and finger because of a terrible smell, eyebrows raised, eyes squeezed narrow. His other arm hangs straight down and is not visible. No candle, no plate, only one hand in the picture"+CUT3
A['smell_c']=(864,768,_sb,'carp',433);A['smell_d']=(864,768,_sb,'carp',434)
import art3
NEW3=art3.build(A,MAN,OBJ,same,PAPER,W,N,E3,CUT3)
for i in(1,2,5,6): A[f'wx{i}']=(640,640,CLEAN+"a strong Victorian labourer walking and pushing, both arms stretched down in front of him, hands closed in fists: one plain loose pale blue shirt without anything over it, completely plain back and shoulders, no straps, no suspenders, no scarf, tan trousers, heavy boots, legs exactly as in the picture.",f'guide/ww{i}',341)
