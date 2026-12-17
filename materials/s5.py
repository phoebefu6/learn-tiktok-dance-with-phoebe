from pagelib import *
from labpose import L, OUT_S, OUT_M, OUT_F, ready, finish
import math
t=math.tan(math.atan(18/26)); q=74; F=236
def side(x,d,alt):  # side view: phone at x, dancer d metres away, q px a metre, phone at 1.2 m
    ph=F-1.2*q; dx=x+d*q; far=d+.62; s=1.7*q/139.5
    up,dn=F-min(2.5,1.2+far*t)*q, F-max(0,1.2-far*t)*q; xu=x+min(far,1.3/t)*q; xd=x+min(far,1.2/t)*q
    cone=f"M{x} {ph} L{xu:.0f} {up:.0f} L{x+far*q:.0f} {up:.0f} L{x+far*q:.0f} {dn:.0f} L{xd:.0f} {dn:.0f} Z"
    lo,hi=max(0,1.2-d*t),min(2.5,1.2+d*t)
    return [ln(cone,CLAYS,1.4,fill=CLAYT), ln(f"M{x-14} {F} H{x+far*q+20:.0f}",INK,2), ln(f"M{x-5} {ph+14} V{F}",MUT,2), box(x-9,ph-15,8,30,INK,INK,2), D("s_stand",dx-60*s,F-150*s,s,alt=alt,ground=False), ln(f"M{dx+26:.0f} {F-lo*q:.0f} V{F-hi*q:.0f}",CLAYI,4)]
f1 = fig("t5a", 300, "Side view of a phone on a stand 1.2 metres high. At 1 metre it sees from 0.51 to 1.89 metres above the floor, so the feet are cut off. At 1.8 metres it sees the floor and well above the head.", "ONE METRE BACK, AND EIGHTY CENTIMETRES MORE",
 side(70,1,False)+side(430,1.8,True),
 [T("L",206 if 0 else 226,70,"1 metre away"), T("S",226,88,"sees from 0.51 m"), T("S",226,104,"to 1.89 m"), T("B",226,124,"feet cut off"), T("L",660,70,"1.8 metres away"), T("S",660,88,"sees the floor"), T("S",660,104,"and up to 2.45 m"), T("B",660,124,"whole body in")],
 "Main camera, 69 degrees from top to bottom, phone level at 1.2 m. The dancer is 1.70 m tall.", "the picture grows with every step you take back")
W=2*2*t*9/16 # width at 2 m
def shot(x,y,w,row,alts,d,al):
    """what the phone shows: row of lab poses at d metres, drawn in a w-wide screen"""
    h=w*16/9; m=w/(2*d*t*9/16); s=1.7*m/139.5; mid=y+h/2; base=mid+1.2*m; n=len(row); cid=f"c{x:.0f}"
    g="".join(L(p,x+w/2+o*m-60*s,base-150*s,s,alt=a,ground=False) for (p,o),a in zip(row,alts))
    return [box(x,y,w,h,(TINT,CLAYT)[al],None,12), f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="12"/></clipPath><g clip-path="url(#{cid})">{g}<path d="M{x} {base:.1f} H{x+w}" stroke="{SOFT}"/></g>', box(x,y,w,h,"none",INK,12)]
f2 = fig("t5b", 330, "Three phone pictures, all from 2 metres. Small arms and medium arms fit. With the arms all the way out both hands are outside the picture.", "SAME SPOT, SAME PHONE, THREE ARM SIZES",
 [c for i,p in enumerate((OUT_S,OUT_M,OUT_F)) for c in shot(60+190*i,46,136,[(p,0)],[i==1],2,i==1)] + [ln("M640 96 V262",CLAY,2)],
 [T("L",128+190*i,304 if 0 else 302,a,"middle") if 0 else T("W" if 0 else "A",128+190*i,66,a,"middle") for i,a in enumerate(["Small, in","Medium, in","All the way, cut"])] + [T("L",658,110,"The picture is 1.56 m wide"), T("S",658,134,"Small needs 0.67 m"), T("S",658,154,"Medium needs 1.17 m"), T("S",658,174,"All the way needs 1.70 m"), T("B",658,206,"Either make the arms smaller,"), T("B",658,223,"or move back to 2.2 metres.")],
 "Computed by the lab: main camera, 2.0 m away, dancer 1.70 m tall.", "the frame decides how big a gesture can be")
need=[("Small",[1.8,1.9,2.9]),("Medium",[1.8,3.2,4.8]),("All the way",[2.2,4.5,None])]
X=lambda m:190+m*96
f3 = fig("t5c", 334, "How far back the phone must be for one, two and three dancers. Small arms: 1.8, 1.9 and 2.9 metres. Medium arms: 1.8, 3.2 and 4.8 metres. Arms all the way: 2.2 and 4.5 metres, and more than 6 for three.", "HOW FAR BACK FOR ONE, TWO AND THREE PEOPLE?",
 [c for i,(_,v) in enumerate(need) for k,m in enumerate(v) for c in [box(X(0),48+82*i+25*k,(m or 6.2)*96,21,(PRI,CLAY,TINT)[k] if m else "#FFFFFF",(DEEP,CLAYI,PRI)[k],5,dash=not m)]] + [ln(f"M{X(4)} 44 V296",INK,2,dash=True)],
 [T("L",36,84+82*i,a) for i,(a,_) in enumerate(need)] + [T("S",X(0)-8,63+82*i+25*k,f"{k+1}","end") for i in range(3) for k in range(3)] + [T("W" if k<2 else "A",X(0)+10,63+82*i+25*k,f"{m} m" if m else "more than 6 m") for i,(_,v) in enumerate(need) for k,m in enumerate(v)] + [T("S",X(4)+8,294,"a room 4 metres deep ends here")],
 "Computed by the lab: main camera, level at 1.2 m, side by side with 10 cm between people.", "a third person costs more floor than you think")
f4 = fig("t5d", 300, "Left: the clip ends with one arm up and restarts with the arms down, so the hand jumps 116 centimetres. Right: the clip ends in the shape it started with, so nothing jumps.", "THE SEAM: WHERE THE LAST PICTURE MEETS THE FIRST",
 [box(34,44,398,216,TINT,PRI), box(448,44,398,216,CLAYT,CLAY)] + [L(finish,70,82,.98), L(ready,262,82,.98), L(ready,484,82,.98,alt=True), L(ready,676,82,.98,alt=True)] + [ln("M124 82 C170 64 218 100 294 166",CLAYI,2.4,arrow=True,dash=True), ln("M600 150 H668",INK,2.4,arrow=True)],
 [T("L",50,64,"Big finish"), T("L",464,64,"Home again"), T("B",234,186,"116 cm","middle"), T("B",234,202,"in one frame","middle"), T("B",634,138,"0 cm","middle")] + [T("S",x,250,a,"middle") for x,a in ((129,"last picture"),(321,"first picture"),(543,"last picture"),(735,"first picture"))],
 "Measured on the lab's dancer, 1.70 m tall. The hand that was up has the furthest to go.", "ending where you began costs one count and no new moves")
k=84; hw=lambda d: d*t*9/16*k
f5 = fig("t5e", 366, "Plan of the staff training room from above. Phone on a shelf, tape line 3.2 metres away, three marks for the dancers inside a strip 2.49 metres wide, door behind the phone.", "THE TRAINING ROOM FROM ABOVE",
 [box(80,50,4*k,3.1*k,"#FFFFFF",INK,4), ln(f"M98 180 L414 {180-hw(316/k):.0f} V{180+hw(316/k):.0f} Z",CLAYS,1.5,fill=CLAYT), box(84,164,10,32,INK,INK,2), ln(f"M{98+3.2*k:.0f} {180-hw(3.2):.0f} V{180+hw(3.2):.0f}",CLAY,4,dash=True)] + [f'<circle cx="{98+3.2*k:.0f}" cy="{180+o*k:.0f}" r="13" fill="{c}" stroke="{e}"/>' for o,c,e in ((-.77,PRI,DEEP),(0,CLAY,CLAYI),(.77,PRI,DEEP))] + [ln(f"M98 298 H{98+3.2*k:.0f}",INK,2), ln("M98 293 V303",INK,2), ln(f"M{98+3.2*k:.0f} 293 V303",INK,2), ln("M80 68 V108",CLAY,6)] + [D("armroll",486+106*i,76,1.1,alt=i==1) for i in range(3)],
 [T("S",92,92,"door"), T("S",88,154,"phone"), T("B",200,290,"3.2 m","middle"), T("A",658,274,"small arms, three in a row","middle"), T("S",658,292,"the dance needs 2.22 m, the picture is 2.49 m","middle"), T("B",658,64,"the dashed line is the tape","middle")],
 "Constructed room, 4.0 by 3.1 m, drawn to scale. The door is behind the phone, so nobody walks into the shot.", "put the tape down first, then learn the steps on it")
bench='''
  <section class="section" id="bench">
    <div class="section-kicker">
      <span class="klabel">The lab</span>
      <h2>Fit a dance into a phone</h2>
    </div>
    <p class="lede">The phone on the left shows what the camera sees. The drawing beside it shows the room from the side. Click the five steps in order, press Play, then move things yourself. Every number comes from the geometry of the lens.</p>
    <div id="dl-bench" class="dl-bench"><p class="dl-note">The lab needs JavaScript to run.</p></div>
  </section>
'''
page(5, 'The <span class="accent">frame lab</span>',
 "An interactive TikTok dance lab: move a phone, change the arms, add dancers and tempo, and see who is cut off, how many eights fit in fifteen seconds and how far the body jumps when the clip loops.",
 "Move the phone, change the arms, add people, and see what stays in the picture.",
 "Move the phone, change the arms, add people, and see what stays in.",
 "Most first attempts fail for one dull reason: somebody is cut off. It has nothing to do with dancing. It is geometry, and you can work it out before anyone puts their shoes on. Tonight you play with a phone, a room and three dancers until everything fits.",
 "Sound on, if you can", "Distance, people, lab", "a tape plan",
 "Two weeks to the party. Remy (constructed) puts the phone on a shelf, stands one metre away and films. No feet. Bo steps back and the hands vanish. Ines joins and only her left half is in the picture. The training room is four metres deep. Will three people fit at all?",
 "The sound starts at a moderate level; check your volume first. If you dance along, clear the floor, look behind you before you step back, and keep it comfortable.",
 "The distance that fits one, two or three people, the reason a wide arm costs so much floor, and a loop with no jump in it.",
 part(1, "distance and lens", "Why your feet disappear",
  "A lens sees a wedge of the world. Close to the phone the wedge is narrow. Further away it is wide. That is all there is to it.", f1,
  card("The angle of a phone", 3, ['Phone makers give the size of a lens as a number of millimetres. The main camera on many phones is about 24 to 26 mm, the front one about 23, the ultra wide about 13. A 26 mm lens held upright sees 69 degrees from top to bottom, 23 mm sees 76, and 13 mm sees 108.', 'At one metre, with the phone level at 1.2 metres, 69 degrees covers from just above your knees to just above your head. At 1.8 metres it covers all of you, with one arm up.'], open_=True),
  card("Why not simply use the ultra wide?", 2, ['It does help. With it, three people with small arms fit at 1.5 metres and not 2.9. But real ultra wide lenses stretch whatever is near the edges, so the people at the ends look broader. The lab uses a perfect lens and does not show that. Phones also cut a little off the picture when they steady a video, so leave a hand\'s width of air all round.'], live=False)) +
 part(2, "arm size and people", "Arms cost floor",
  "The upright picture is only a little more than half as wide as it is tall. So the width runs out first, every time somebody opens their arms.", f2,
  card("One, two, three people", 3, [f3.strip(), 'One person needs about two metres whatever they do. The second and third depend completely on the arms. Three people with medium arms need 4.8 metres, which is longer than many rooms. With small arms they need 2.9. This is a good reason why group dances on phones keep the elbows in.']),
  card("Other ways out", 2, ['<strong>Stagger.</strong> Put one person in front and two behind, in the gaps. <strong>Take turns.</strong> One dancer per eight, stepping in and out. <strong>Go up.</strong> The picture has spare height, so send the arms to the ceiling. <strong>Turn the phone on its side</strong> if the clip will be shown on a television at a party and nowhere else. Then you have a stage again.'], live=False)) + bench +
 part(3, "time and the loop", "Coming home on time",
  "Two more things are measured in the lab: how many eights fit in fifteen seconds, which you met in session 2, and how far a body jumps when the clip starts again.", f4,
  card("What the button shows", 3, ['Set the last picture to Big finish and the lab\'s hand jumps 116 centimetres in a single frame when the clip restarts. Press <strong>End where you began</strong> and the jump is zero. The steps before it are the same. Only the last count is different.', 'Big finishes are still good. At a party, where the clip plays once and people clap, you want one. On a feed, where it comes round again, the quiet ending is the clever one.'], open_=True),
  card("What the lab cannot show you", 2, ['Whether the dance is any good. It knows about lenses, centimetres and seconds. It does not know that Bo is funny or that Dot will cry. The dancers are drawings, with an arm span set equal to their height, which is close to true for many people and not for all. And it has only one routine.']),
  real("The shelf and the shoe.", "Look behind the next dance clip you see. The phone is probably leaning on a mug, a shoe or a stack of books. Somebody walked back and forth six times to get that right.")) +
 demo("Make a tape plan", "Remy uses the lab first and the tape second. Ten minutes here saves an evening of filming again. You need a tape measure, some tape and the size you chose in session 3.", f5,
  [("Measure the room.", "Only the direction the phone will look.", "the room", "4.0 m deep, 3.1 m wide\nshelf at 1.2 m"),
   ("Try the plan in the lab.", "Three dancers, medium arms. Then small.", "Remy's lab notes", "3 people, medium arms: needs 4.8 m. No.\n3 people, small arms:  needs 2.9 m. Yes!"),
   ("Choose a distance with some air.", "Add a little to the lab's number.", "distance", "Tape at 3.2 m. Dance needs 2.22 m,\npicture is 2.49 m. About 13 cm spare each side."),
   ("Fix the tempo and the cut.", "Use your slice map.", "time", "96 bpm. Three eights. 15.0 seconds. No time left over."),
   ("Choose an ending.", "Will it play once, or round and round?", "ending", "TWO ENDINGS\nparty screen: big finish, arms up\nphones: back to the first picture"),
   ("Now plan yours.", "Lab first, tape second.", "your tape plan", "ROOM: ____ m deep   PHONE AT: ____ m high\nPEOPLE: ____   ARMS: small / medium / all the way\nLAB SAYS: ____ m   TAPE AT: ____ m\nTEMPO: ____   EIGHTS: ____   TIME LEFT: ____ s\nENDING: big finish / home again")],
  tip("Film the empty tape.", "Before anyone dances, record five seconds of the empty floor. Look at the edges. You will find the bin, the badge on the chair and the window with somebody in it.")),
 [("Find your own number.", "Set your height and your favourite arm size. How far back for you?"), ("Break it on purpose.", "Put the phone low and tilt it up 20 degrees. What is cut first?"), ("Close one loop.", "Take a dance you know. What would you change on the last count?"), ("Measure one room.", "How many people could dance in your kitchen, with small arms?")],
 [("The feet are cut off and the phone is level. What fixes it most simply?", ["A louder song", "Move the phone further away", "Wider arms", "A faster tempo"], 1, "The wedge the lens sees grows with distance. In the lab 1.8 metres is enough for one person."),
  ("Three people with medium arms do not fit in a four-metre room. What is a good answer?", ["Film one leg each", "Turn the sound off", "Stand closer to the phone", "Make the arms smaller, or stagger the dancers"], 3, "Small arms bring the distance down from 4.8 to 2.9 metres. Staggering hides the gaps in another way."),
  ("How do you make the jump at the loop zero?", ["End in the shape you started with", "Use a longer clip", "Choose a wide lens", "Film it twice"], 0, "The last picture and the first picture sit side by side. If they are the same, nothing jumps.")],
 [(0,"GSMArena, Mac Observer and Moment","Phone lenses: about 24 to 26 mm, 23 mm and 13 mm (extracts)"),(0,"Scantips, field of view","Angle = 2 x arctangent of half the picture over the focal length"),(1,"Geometry","The wedge of a perfect lens; the long side taken as 36 mm"),(1,"The lab","Constructed dancer, checked by a second program on over 80,000 settings"),(0,"Vimeo and CapCut guides","Matching the last picture to the first (extracts)"),(1,"NHS, How to warm up","At least six minutes")],
 [("1.8 m","One person, head to toe, main camera."),("2.9 m","Three people, small arms."),("4.8 m","Three people, medium arms."),("Width","Runs out first. Arms cost floor."),("Big finish","Great once. Jumps in a loop."),("Home again","Last picture equals first. No jump.")],
 "The dance fits. Session 6 asks the last questions: who is in the picture, who gets the credit, and whether anyone outside the room needs to see it at all.",
 scripts=f'<script src="../assets/dance-poses.js?v={V}"></script>\n<script src="../assets/dance-rig.js?v={V}"></script>\n<script src="../assets/dance-beat.js?v={V}"></script>\n<script src="../assets/dl-live.js?v={V}"></script>\n')
