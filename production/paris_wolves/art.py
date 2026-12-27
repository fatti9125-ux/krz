"""Art list, Paris Wolves opening minute. One place per idea, nothing shared with the Gevaudan sample."""
PAPER="isolated on a completely plain flat white background, nothing else in the picture, no frame, no text"
LINE="black ink brush outline with varying thick-and-thin line and tapered ends, flat muted watercolour wash fills with mottled edges, a strip left unpainted on the lit side, one shadow tone, few details. "
MAN="Hand-drawn 2D editorial illustration for a historical animated documentary set in Paris in the year 1450, "+LINE+"Late medieval clothes only: hoods, coifs, linen wimples, wool tunics, hose, no buttons, no modern hats. Expressive weathered adult faces with long noses and heavy brows, not cute. "
OBJ="Hand-drawn 2D editorial illustration for a historical animated documentary, "+LINE+"No people, no faces. "
WOLF="Hand-drawn 2D editorial illustration of realistic wild wolves, correct wolf anatomy, not cute, not a dog, "+LINE+"No people. "
NIGHT="Hand-painted 2D editorial illustration, flat gouache shapes with soft edges, no black outlines, visible brush texture. "
SIL="Solid pure black silhouette, hand-cut brushy ink edges, no interior detail, flat 2D illustration. "
A={
 'nd':(1024,1152,OBJ+"The west front of Notre-Dame de Paris cathedral seen straight on: two tall square bell towers, big round rose window, row of statues, three pointed portals, pale grey-lilac limestone, snow on the ledges, broad simple planes, "+PAPER,None,1),
 'crowd':(1536,704,MAN+"A dense crowd of medieval townspeople seen from behind, from the shoulders up, packed side by side in overlapping rows: brown, moss, rust and slate hoods with long tails, white linen coifs and veils, one basket on a head, "+PAPER,None,2),
 'seine':(1536,768,"Hand-painted watercolour and ink landscape illustration, winter 1450: a frozen pale blue river with cracked ice, crooked timber-framed medieval houses with snowy roofs along both banks, a small wooden watermill, a rowing boat stuck in the ice, bare trees, loose brush edges, empty paper sky, no people, "+PAPER,None,3),
 'cobbles':(1536,704,"Hand-painted watercolour and ink illustration, ground-level view across rounded wet cobblestones glazed with ice and frozen brown mud, puddles with thin cracked ice, cold blue highlights, rust brown shadows, ragged brush edges, no people, "+PAPER,None,4),
 'legs':(1152,832,MAN+"Only the lower legs of three medieval people walking to the right, seen from ground level, cut off at the knees by the top edge: wooden clogs with straw, worn pointed leather shoes with green hose, a rust red skirt hem with wooden pattens, mud splashes, "+PAPER,None,5),
 'legs2':(1152,832,MAN+"Only the lower legs of three medieval peasants on a street, seen from ground level, cut off at the knees by the top edge: first wears plain chunky carved wooden clogs stuffed with straw, second wears brown hose and soft flat one-piece leather ankle shoes with long pointed toes, no heels, no laces, no buckles, third is a woman in a long ankle-length rust red wool skirt with muddy hem standing on wooden platform pattens, "+PAPER,None,31),
 'slip':(896,896,MAN+"One medieval peasant man losing his balance on ice, body leaning far backwards, both arms flung out wide, one leg kicked high in the air, startled wide eyes and open mouth, a brown felt hood with short shoulder cape, knee-length belted ochre wool tunic, full-length grey wool hose covering his whole legs, soft flat pointed leather shoes without heels or laces, full body from head to feet, "+PAPER,None,38),
 'slinkC':(1024,640,SIL+"One lean wolf trotting in side profile facing right, body low, head low, tail down, the moment when all four legs gather and cross under its belly, paws close together in the middle, "+PAPER,None,32),
 'pack':(1280,832,WOLF+"Five snarling thin grey and brown wolves pressed tightly together back to back, cornered, heads low, teeth bared, ears flat, each facing a different way, "+PAPER,None,6),
 'ringmen':(832,1024,SIL+"Three medieval townsmen in long hoods standing close together seen from behind, holding raised sticks, axes and flails, full body, "+PAPER,None,7),
 'thin':(1280,832,WOLF+"One starving wolf in side profile facing right, walking slowly, head hanging, every rib showing clearly on its chest, sunken belly, sharp hip bone, thin legs, dirty matted brown-grey fur in clumps, long thin tail, "+PAPER,None,8),
 'courtaud':(1344,896,WOLF+"One huge powerful old grey male wolf in side profile facing left, standing tall with chest out and thick shaggy ruff, scarred muzzle, amber eye. His tail has been cut off: there is only a very short blunt stump at his rump, no tail, "+PAPER,None,9),
 'courtaud2':(1344,896,"Identical picture of the same grey wolf, but his long tail is gone: it was cut off long ago. His rump is smooth and rounded with only a tiny short blunt furry nub where the tail began, white background visible behind his hind legs. Change nothing else.",'courtaud',30),
 'gossip':(1152,832,MAN+"Three frightened Paris townspeople huddled close, heads together, whispering: an old woman in a white wimple with a hand beside her mouth, a fat baker in a floury coif with wide eyes, a thin man in a mustard yellow hood looking over his shoulder, waist-up, "+PAPER,None,10),
 'face':(1024,1024,NIGHT+"Head of a huge old grey wolf, front view, staring straight at us, torn left ear, scar across the muzzle, thick ruff, glowing amber eyes, closed mouth, cold slate, blue-grey and off-white fur in big flat brush planes, painted on a completely plain flat bright green background",None,11),
 'face_blink':(1024,1024,"Identical picture. Only the eyes change: both eyes are closed, eyelids down. Everything else stays exactly the same.",'face',12),
 'wall':(1536,864,NIGHT+"Moonlit night, wide view of a high medieval city wall of pale teal-grey stone running across the picture with two round towers, in the middle a big broken gap with fallen rubble, dark roofs of the city behind, snowy ground in front, empty dark indigo sky in the upper third, no moon, no people, no animals, no text",None,13),
 'slinkA':(1024,640,SIL+"One lean wolf creeping forward in side profile facing right, body low, head low, front leg stretched forward, tail down, "+PAPER,None,14),
 'slinkB':(1024,640,"Same black wolf silhouette, same size and place, next step of the walk: the legs have changed over, front legs under the body, back leg stretched behind. Pure black on plain white.",'slinkA',15),
 'candle':(512,768,OBJ+"One thick stub of a cream tallow candle with wax drips, standing in a small black iron dish, unlit, no flame, "+PAPER,None,16),
 'bell':(832,896,OBJ+"One huge old bronze church bell hanging from a thick oak yoke with iron straps, front view, green patina, dents, clapper visible below, "+PAPER,None,17),
 'belfry':(1536,864,SIL+"View from inside a dark gothic bell tower through three tall pointed open arches, thick black stone columns, the sky seen through the arches is plain white, no bell, no text",None,18),
 'spears':(1344,896,MAN+"Four grim medieval townsmen advancing to the right side by side with long wooden spears levelled forward, one in a kettle helmet, one in a quilted gambeson, one in a rust hood, one bald with a beard, knees bent, full body, side view, "+PAPER,None,19),
 'woman':(832,1024,MAN+"An angry medieval washerwoman hurling a stone, right arm drawn far back behind her head, other arm forward, facing right, white linen veil, sleeves rolled up, plum dress with apron, full body, "+PAPER,None,20),
 'boy':(704,896,MAN+"A scruffy medieval boy of about ten in a patched green tunic and brown hood throwing a stone to the right with his whole body, mouth open, full body, "+PAPER,None,21),
 'snap':(1152,896,WOLF+"Two wolves twisting and snapping in a wild tangle, one jumping up with its body twisted and jaws wide open, the other spinning low and biting at the air, snow flying, dynamic, "+PAPER,None,22),
 'topA':(640,640,MAN+"Bird's-eye view from directly overhead, looking straight down on one medieval man in a round brown hood: we see only the top of his hood, his shoulders and both arms holding a long spear that points straight up to the top edge of the picture, "+PAPER,None,23),
 'topB':(640,640,MAN+"Bird's-eye view from directly overhead, looking straight down on one medieval woman in a white linen veil: we see only the top of her head, her shoulders in a rust red dress and both arms reaching toward the top edge of the picture, "+PAPER,None,24),
 'topwolf':(832,640,WOLF+"Bird's-eye view from directly overhead, looking straight down on the back of one grey wolf stretched out running to the right, we see its spine, shoulders, ears and four legs spread, "+PAPER,None,25),
 'topC':(640,640,MAN+"High-angle view, one person seen from above with the head big and near the top and the body shrinking away below, face looking up angrily: an old man with a long white beard and dark red hood, both hands raised high above his head gripping a wooden pitchfork whose prongs point to the top edge, "+PAPER,None,33),
 'topD':(640,640,MAN+"High-angle view, one person seen from above with the head big and near the top and the body shrinking away below, face looking up angrily: a young woman in a dark blue headscarf and grey dress, one arm stretched up above her head holding a jagged stone near the top edge, "+PAPER,None,34),
 'topE':(640,640,MAN+"High-angle view, one person seen from above with the head big and near the top and the body shrinking away below, face looking up angrily: a fat bald man with a black moustache and mustard yellow tunic, one arm stretched up above his head swinging a heavy wooden club that points to the top edge, "+PAPER,None,35),
 'spears2':(1344,896,MAN+"Four medieval townsmen charging to the right in profile, each gripping a long spear horizontally in both hands at waist height, all four iron spear points stick out far in front of them at the right side of the picture, aimed right. One in a kettle helmet, one in a quilted gambeson, one in a rust red hood, one bald with a beard, leaning forward, soft flat leather shoes, full body, "+PAPER,None,36),
 'boy2':(704,896,"Same boy, same pose, same stone, same face and hood, but instead of shorts and socks he wears a knee-length patched green tunic and full-length brown wool hose covering his whole legs, and soft flat pointed medieval leather shoes without laces.",'boy',37),
 'towers':(1536,864,NIGHT+"Extreme worm's-eye view from the ground looking steeply up at the two huge square gothic towers of a cathedral, strong converging perspective, dark plum stone against a blazing orange and crimson dusk sky, snow falling none, wide strip of snowy ground along the bottom, no people, no animals, no text",None,26),
 'stand':(832,640,SIL+"One wolf standing in side profile facing right, head raised, howling, tail hanging, "+PAPER,None,27),
 'lie':(832,640,SIL+"One wolf lying down flat on its side on the ground, asleep, legs stretched out, side view, "+PAPER,None,28),
 'phone':(1536,960,MAN.replace("set in Paris in the year 1450, ","").replace("Late medieval clothes only: hoods, coifs, linen wimples, wool tunics, hose, no buttons, no modern hats. Expressive weathered adult faces with long noses and heavy brows, not cute. ","")+"Two modern hands holding one black smartphone sideways in landscape position, seen from the front, both thumbs at the left and right edges, the large screen is completely blank white, sleeves of a teal hoodie, no face, "+PAPER,None,29),
}
from art2 import build
A.update({k:(int(w/.84*.92),int(h/.84*.92),*r) for k,(w,h,*r) in build(PAPER,MAN,OBJ,WOLF,NIGHT,SIL).items()})
A={k:(int(w*.84)//16*16,int(h*.84)//16*16,*r) for k,(w,h,*r) in A.items()}

# ---- motion drawings: every pose of a cycle redrawn over a jointed guide (wolfrig.py / manrig.py)
CLEAN="Redraw this rough cut-out figure as a finished hand-drawn 2D editorial illustration, "+LINE+"Keep exactly the same pose, same size, same position of every leg and paw or foot, same direction. Plain flat white background, no ground, no shadow. "
CY={'rg':(832,512,CLEAN+"It is a realistic wild grey wolf running at full gallop: realistic wolf head with long muzzle and pointed furry ears, thick neck ruff, lean belly, bushy tail, thin sinewy legs, shaggy grey fur with pale belly, amber eye. Not a dog, not cute.",51),
 'rw':(832,512,CLEAN+"It is a realistic starving wild brown-grey wolf walking: realistic wolf head with long muzzle and pointed furry ears, matted fur, visible ribs, bushy tail, thin sinewy legs, pale belly, amber eye. Not a dog, not cute.",52),
 'mw':(640,640,CLEAN+"It is a tired medieval townsman walking: long nose, stubble, brown hood with long tail, belted ochre wool tunic, grey wool hose, soft pointed leather shoes, real hands with fingers.",53),
 'mr':(640,640,CLEAN+"It is an excited medieval townsman running fast: open mouth, long nose, white linen coif, belted green wool tunic, brown hose, soft pointed leather shoes, real hands with fingers.",54)}
CY.update({
 'kg':(832,640,CLEAN+"It is a grim medieval raider on a black war horse at full gallop: realistic powerful horse with lean muscular horse legs, knees, hocks and hooves, flowing mane and tail. The rider has a weathered long-nosed adult face with stubble, an iron kettle helmet, grey chainmail hood, cloth folds, dark cloak flying behind, real fingers, red saddle cloth, one hand on the reins, the other holding a spear with an iron tip.",61),
 'hg':(832,640,CLEAN+"It is a royal huntsman on a chestnut brown horse at full gallop: realistic athletic horse with lean muscular horse legs, knees, hocks and hooves, flowing dark mane and tail. The rider has a weathered long-nosed adult face with a short beard, a green wool tunic with folds, a rust red hood, real fingers, red saddle cloth, one hand on the reins, the other holding a hunting spear.",62),
 'kw':(832,640,CLEAN+"It is a tired medieval knight riding a pale grey horse at a calm walk: realistic horse with lean muscular horse legs, knees, hocks and hooves, dark mane and tail. The rider has a weathered long-nosed adult face with stubble, an iron helmet, grey chainmail hood, dark cloak with folds, real fingers, red saddle cloth, one hand on the reins, the other holding an upright spear.",63),
 'ms':(640,640,CLEAN+"It is a grim medieval foot soldier marching: iron kettle helmet, grey mail hood, long nose, stubble, belted pale linen tunic with a small red cross on the chest, brown hose, soft pointed leather shoes, real hand with fingers gripping one long upright spear.",64),
 'mc':(640,640,CLEAN+"It is an angry medieval foot soldier running and charging: iron helmet, grey mail hood, long nose, open shouting mouth, belted pale linen tunic with a red cross on the chest, brown hose, soft pointed leather shoes, both hands with real fingers gripping one long spear levelled forward.",65),
 'ww':(640,640,CLEAN+"It is a tired medieval peasant woman walking: long nose, white linen veil, long blue wool dress down to the ankles with a white apron, wicker basket hanging from her hand, leather shoes.",66),
 'lgz':(640,640,CLEAN+"It is only the legs of a walking medieval man, cut off flat at the waist, no upper body at all: pale grey wool hose with a few creases and flat brown leather shoes.",67),
 'cw':(832,512,CLEAN+"It is a huge powerful scarred old grey wolf walking: realistic wolf head with long scarred muzzle, one torn ear, thick shaggy neck ruff, strong legs, amber eye. It has no tail at all, only a tiny blunt stump on the rounded rump. Not a dog, not cute.",68),
 'cg':(832,512,CLEAN+"It is a huge powerful scarred old grey wolf running at full gallop: realistic wolf head with long scarred muzzle, one torn ear, thick shaggy neck ruff, strong legs, amber eye. It has no tail at all, only a tiny blunt stump on the rounded rump. Not a dog, not cute.",69),
 'hd':(832,512,CLEAN+"It is a lean medieval hunting hound, a greyhound-like dog, running at full gallop: smooth very short cream and brown coat, long drooping floppy ears, thin whip tail, red leather collar, friendly dog head, brown eye. Not a wolf, no thick fur.",70),
 'ox':(832,512,CLEAN+"It is a strong brown medieval plough ox walking: realistic ox with correct cattle legs and cloven hooves, two pale curved horns, pink-grey muzzle, tufted tail, a wooden yoke collar on the neck.",71)})
for k,(w,h,p,s) in CY.items():
    for i in range(8): A[f'{k}{i}']=(w,h,p,f'guide/{k}{i}',s)
# ---- new places and acting poses: x0 is the first drawing, x1.. are redrawn from it so the person stays the same
SAME="Keep exactly the same drawing style, same person, same face, same clothes, same colours, same size, same place in the picture, feet in the same place, plain flat white background. Change only the pose: "
A['wmaster']=(1408,864,"Redraw this wolf in exactly the same pose, same size, same place, same colours, same ink and watercolour style, much sharper and more detailed. Clean closed black ink outline around the whole body and every leg and paw, fur hatching, plain flat white background, no ground, no shadow.",'rw1',80)
A['jungle']=(1536,864,NIGHT+"Inside a huge deep old oak forest seen from the side at misty dawn, giant mossy tree trunks close to us and hundreds of trunks fading into pale mist behind, ferns and roots, a wide clear flat level forest floor of brown leaves and moss running straight across the whole lower third from left to right, no people, no animals, no text",None,81)
A['jungle2']=(1536,864,NIGHT+"Edge of a dark wild forest at blue dusk seen from the side, tall black pine and oak trunks, tangled branches, a big pale full moon behind the trees, a flat level open snowless grassy forest floor across the whole lower third, no people, no animals, no text",None,82)
A['grave']=(1040,640,OBJ+"One fresh low mound of dark brown earth with loose clods, a crooked simple wooden cross standing at its right end, a dug hole at the left end of the mound, a few grass tufts, side view, no animals, "+PAPER,None,83)
G_="A sturdy medieval gravedigger in side view facing right, brown hood, rolled sleeves, belted grey tunic, brown hose, leather boots, full body from head to feet, "
A['gd0']=(704,768,MAN+G_+"bending forward and pushing a long wooden spade with an iron blade down into the ground in front of him with both hands and one foot on the blade, "+PAPER,None,84)
for i_,t_ in enumerate(("he bends low and levers the spade upwards, the iron blade is full of brown earth, just above the ground","he stands upright and holds the spade level at chest height, loaded with brown earth, looking to the right","he swings the spade up over his shoulder to the left and the brown earth flies off the blade behind him")): A[f'gd{i_+1}']=(704,768,SAME+t_+".",'gd0',85+i_)
C_=dict(ca="A stout bearded medieval townsman in a moss green tunic and brown hood",cb="A cheerful medieval townswoman in a blue wool dress, white apron and white linen veil",cc="A lean old medieval man with a white beard, rust red hood and grey belted tunic",cd="A laughing medieval boy of about ten in a white coif and ochre tunic",ce="A young medieval blacksmith with rolled sleeves, leather apron and black curly hair")
for j_,(k_,t_) in enumerate(C_.items()):
    A[k_+'0']=(512,832,MAN+t_+", cheering with joy, mouth wide open, both arms stretched straight up high above the head with open hands, seen from the front, full body from raised hands to feet, "+PAPER,None,90+j_)
    A[k_+'1']=(512,832,SAME+"the arms are now bent, both fists beside the shoulders, knees slightly bent, mouth open.",k_+'0',95+j_)
    A[k_+'2']=(512,832,SAME+"the person is now clapping, both hands together in front of the chest, big smile.",k_+'0',100+j_)
A['hwl']=(1040,832,"Redraw this wolf in exactly the same pose, same size, same place, same colours, same ink and watercolour style. Change only the mouth: it is howling at the sky, jaws open, round lips, small dark open mouth with a few teeth. Clean closed black ink outline, plain flat white background, no ground, no shadow.",'guide/hwl',106)

# ---- throwing and writing in real drawn poses
TH_="An angry medieval washerwoman in a white linen veil, white rolled-up sleeves, plum dress and pale apron, seen from the side facing right, "
A['w0']=(832,1024,SAME.replace("feet in the same place","feet in the same place, same white veil and plum dress")+"she winds up to throw: her right arm is drawn far back behind her, elbow bent, the whole hand with all fingers wrapped around one rough grey stone the size of a fist, the body leans back, her left arm points forward.",'woman',120)
A['w1']=(832,1024,SAME+"she is in the middle of throwing: her right arm is stretched up high above and in front of her head, open empty hand with spread fingers, the body leans forward, her left arm is pulled back to her side, no stone.",'woman',121)
A['w2']=(832,1024,SAME+"she has just thrown: her right arm is stretched out straight forward and down to the right at waist height with an open empty hand, upper body bent forward, her left arm behind her back, mouth open shouting, no stone.",'woman',122)
A['b0']=(832,896,SAME+"he winds up to throw: his right arm is drawn far back to the left behind his head, elbow bent, his hand grips one rough grey stone the size of a fist, his other arm points forward to the right, the body leans back.",'boy2',123)
A['b1']=(832,896,SAME+"he has just thrown: his right arm is stretched straight forward to the right at shoulder height, open empty hand with spread fingers, his left arm swings back to the left, the body leans far forward, no stone.",'boy2',124)
A['qh']=(1408,768,MAN+"Close-up of one right hand writing with a white goose feather quill, seen from above, tip of the quill at the far left of the picture pointing down-left, fingers and thumb pinching the shaft just above the inky tip, the whole long forearm in a wide black wool sleeve with soft folds and ink outline runs from the hand diagonally across the picture and leaves it at the right edge, only one hand, only one feather, "+PAPER,None,125)
A['scw']=(944,800,"Keep exactly the same drawing style, same old clergyman, same black robe, same cap, same desk, same book, same size, same place in the picture, plain flat white background. Change only this: his head is bent down and his eyes look down at the open book while he writes with the goose quill, and there is no candle and no flame on the desk.",'scribe',126)
# ---- second drawn pose for people who only turned their heads: k -> k_b
IM={k:None for k in('burgund','churchman','farmer','vintner','washer','shepherd','shepold','shepboy','chartier','hungry','mirror','plaguedoor','burial','bed','scribefear','hear','freeze','armagnac')}
P2=dict(burgund="he angrily raises his right fist beside his face, the other hand stays on the sword hilt",
 churchman="he raises both hands in front of his chest, palms open, in a questioning gesture, sleeves falling back from the wrists",
 farmer="he wipes the sweat from his forehead with the back of his free right hand, the other hand still holds the tool on his shoulder",
 vintner="she holds up one bunch of purple grapes in her raised right hand at shoulder height",
 washer="she lifts one wet white cloth high up in her raised right hand, the other arm still holds the wooden tub on her hip",
 shepherd="he raises his free hand to his forehead to shade his eyes and looks into the distance, the other hand still holds the tall crook",
 shepold="he raises one arm and points to the side with a stretched finger, the other hand stays the same",
 shepboy="he raises one hand and waves with open fingers, the other hand stays the same",
 chartier="he lets the paper hang from one hand and holds the other hand against his forehead in horror",
 hungry="the woman stretches out both arms and gives the loaf of bread to the boy, the boy stretches both hands up and takes the bread, the girl holds both hands on her belly",
 mirror="the man raises one arm and touches the mirror glass with his open hand",
 plaguedoor="the man raises one arm and knocks on the door with his fist",
 burial="the man on the left and the woman on the right have folded their hands in prayer in front of the chest, the priest raises one hand in blessing over the coffin",
 bed="the person has pulled the white blanket up to the chin with both hands, only eyes and nose look out over it",
 scribefear="he holds both hands against his cheeks in shock, the quill is falling through the air beside him",
 hear="one hand is raised and held behind the ear, listening",
 freeze="the arms are crossed tightly over the chest, both hands rub the upper arms, shivering with cold",
 armagnac="he points forward to the right with a stretched arm and finger, shouting")
for i_,(k_,t_) in enumerate(P2.items()): A[k_+'_b']=('raw',0,SAME+t_+".",k_,140+i_)
def _wh(k):
    """Size of the picture that is redrawn, rounded to what the painter accepts."""
    import cv2,os
    p=os.path.join(os.environ.get('KRZ_RAW',os.path.join(os.path.dirname(os.path.abspath(__file__)),'art')),k+'.png')
    if not os.path.exists(p): return 832,832
    h,w=cv2.imread(p).shape[:2];return w//16*16,h//16*16
for k_ in P2: A[k_+'_b']=(*_wh(k_),*A[k_+'_b'][2:])
del IM
