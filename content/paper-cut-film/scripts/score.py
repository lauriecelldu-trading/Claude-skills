"""Original 6/8 folk score from a short chord-and-motif plan, played with a General MIDI soundfont."""
import mido,numpy as np,subprocess,soundfile as sf,random,shutil,os
from core import B
SR=44100;rr=random.Random(4);notes=[]
def n(ch,b,d,p,v):notes.append((ch,b,d,int(p),int(max(1,min(127,v)))))
CH={'Am':(9,[0,3,7]),'A':(9,[0,4,7]),'Dm':(2,[0,3,7]),'D':(2,[0,4,7]),'E':(4,[0,4,7]),'F':(5,[0,4,7]),'G':(7,[0,4,7]),'C':(0,[0,4,7]),'Em':(4,[0,3,7]),'F#m':(6,[0,3,7])}
def scale(major,ch):
    s={9,11,1,2,4,6,8} if major else {9,11,0,2,4,5,7}
    if not major and ch=='E':s={9,11,8,2,4,5,0}
    return s
def line(ch,major,mot,reg=76):
    root,iv=CH[ch];sc=sorted(scale(major,ch)|{(root+i)%12 for i in iv});r=min((p for p in range(reg-7,reg+6) if p%12==root),key=lambda p:abs(p-reg+2))
    lad=[p for p in range(r-14,r+26) if p%12 in sc];k=lad.index(r);return [None if m is None else lad[k+m] for m in mot]
_=None
M={'a':[0,1,2,4,2,1],'b':[4,3,2,2,1,0],'c':[0,_,2,4,_,2],'d':[7,6,5,4,3,2],'e':[4,_,_,2,_,1],'f':[2,1,0,2,4,7],'g':[0,_,_,_,_,_],'h':[4,5,4,2,1,2],'i':[2,_,4,7,_,4],'j':[7,_,_,4,_,_]}
FEELS=('full','light','pizz','soft','party','drive')
PROGRAMS={0:(25,104,52),1:(24,92,80),2:(21,74,40),3:(32,108,64),5:(45,96,88),6:(9,70,30),7:(21,92,60),8:(48,62,64)} # channel:(GM program, volume, pan): lead, guitar, accordion, bass, pizzicato, glockenspiel, soft lead, strings
def compose(S,end,seconds,programs=None,intro=None,button=True):
    """S: [(start_beat,'Am E Am E',major,'c b a g',volume,feel)], one chord and one motif per 2 beats.
    intro: [(beat,midi_note)] music-box notes. end: beat of the final chord. Returns stereo samples, or None without fluidsynth."""
    notes.clear()
    for b,p in intro or []:n(5,b,.3,p,70);n(6,b,.5,p,52)
    for st,cs,mj,ms,vol,feel in S:
        cs=cs.split();ms=ms.split()
        for i,(c,m) in enumerate(zip(cs,ms)):
            b=st+2*i;root,iv=CH[c];bass=min((p for p in range(33,50) if p%12==root),key=lambda p:abs(p-41));tri=sorted(((root+x)%12+60 if (root+x)%12+60>=59 else (root+x)%12+72) for x in iv)
            # bass
            if feel=='soft':n(3,b,1.6,bass,74*vol);n(3,b+1,.9,bass+7,54*vol)
            else:
                n(3,b,.7,bass,90*vol);n(3,b+1,.6,bass+(7 if bass<43 else -5),80*vol)
                if feel in('drive','party'):n(3,b+1.667,.3,bass+(12 if bass<40 else 0),66*vol)
            # guitar strum: oom-pa-pa in 6/8
            for q in range(6):
                if feel=='soft':
                    p=(tri+[tri[0]+12])[[0,1,2,3,2,1][q]];n(1,b+q/3,.6,p-0,58*vol)
                elif q%3:
                    for j,p in enumerate(tri):n(1,b+q/3+j*.012+rr.uniform(0,.01),.22,p,(66 if q%3==1 else 54)*vol)
            # accordion bed
            if feel in('full','party','soft','drive'):
                for p in tri:n(2,b,1.9,p-(12 if p>70 else 0),(44 if feel!='soft' else 50)*vol)
            # melody
            L=line(c,mj,M[m],79 if feel!='soft' else 76)
            q=0
            while q<6:
                p=L[q]
                if p is None:q+=1;continue
                d=1
                while q+d<6 and L[q+d] is None:d+=1
                v=(96 if q%3==0 else 78)*vol
                if feel=='soft':n(7,b+q/3,d/3*.98,p,v*.80);(d>=2) and [n(0,b+q/3+t/12,.09,p,40+6*(t%2)) for t in range(d*4)]
                else:
                    if d>=2: # mandolin tremolo
                        for t in range(d*4):n(0,b+q/3+t/12,.09,p,v*(.60+.25*(t%2==0)))
                    else:n(0,b+q/3+rr.uniform(-.008,.008),.3,p,v)
                    if feel in('pizz','light'):n(5,b+q/3,.25,p,v*.72);feel=='pizz' and q%3==0 and n(6,b+q/3,.5,p+12,v*.42)
                    if feel=='party':n(2,b+q/3,d/3*.9,p,v*.62);q%3==0 and n(6,b+q/3,.4,p+12,v*.35)
                    if feel in('full','drive') and i%2:n(2,b+q/3,d/3*.85,p-12,v*.5)
                q+=d
            if feel=='party' or (feel=='drive'):
                for p in tri:n(8,b,2,p+(12 if feel=='party' else 0),42*vol)
            # percussion: tambourine, claps, low frame drum
            for q in range(6):
                if feel=='soft':q%3==0 and n(9,b+q/3,.1,54,34)
                else:n(9,b+q/3+rr.uniform(-.006,.006),.1,54,(74 if q%3==0 else 44 if q%3==1 else 54)*vol)
            if feel!='soft':
                n(9,b,.2,64,72*vol);n(9,b+1.667,.2,63,56*vol)
                if feel in('party','full','drive'):n(9,b+1,.2,39,(58 if feel!='party' else 78)*vol)
                if feel in('party','drive'):n(9,b,.2,36,80*vol);n(9,b+1,.2,36,58*vol)
        if feel!='soft':n(9,st,.5,49,58*vol)
        # fill into the next section
        e=st+2*len(cs)
        if e<end:
            for k in range(3):n(9,e-1+k/3,.1,65 if k<2 else 66,58+12*k)
    if button:
        for p in(57,61,64,69):n(1,end,2.6,p,84);n(2,end,2.2,p,62);n(8,end,2.6,p+12,58)
        n(3,end,2.4,33,100);n(9,end,1,49,86);n(9,end,.3,54,100);n(9,end,.3,39,96)
        for t in range(24):n(0,end+t/12,.09,81,92-2.6*t)
        n(6,end,1,93,70)
    N=int((seconds+1)*SR);sfont=next((p for p in('/usr/share/sounds/sf2/FluidR3_GM.sf2','/usr/share/sounds/sf2/default-GM.sf2','/usr/share/sounds/sf2/TimGM6mb.sf2') if os.path.exists(p)),None)
    mid=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mid.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=int(B*1e6)))
    PR=dict(PROGRAMS,**(programs or {})) if not programs else {**PROGRAMS,**programs}
    for c,(p,v,pan) in PR.items():
        tr+= [mido.Message('program_change',channel=c,program=p),mido.Message('control_change',channel=c,control=7,value=v),mido.Message('control_change',channel=c,control=10,value=pan),mido.Message('control_change',channel=c,control=91,value=48)]
    tr.append(mido.Message('control_change',channel=9,control=7,value=88))
    ev=[]
    for ch,b,d,p,v in notes:ev+=[(b,1,ch,p,v),(b+d,0,ch,p,0)]
    ev.sort(key=lambda e:(round(e[0]*480),e[1]));last=0
    for b,on,ch,p,v in ev:
        k=max(0,round(b*480));tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=k-last));last=k
    mid.save('score.mid')
    if not(shutil.which('fluidsynth') and sfont):print('WARNING: no fluidsynth or soundfont, so there is no music. Run setup.sh.');return None
    subprocess.run(['fluidsynth','-ni','-g','0.7','-r',str(SR),'-F','music.wav',sfont,'score.mid'],check=True,capture_output=True)
    mus,_r=sf.read('music.wav');return np.pad(mus,((0,max(0,N-len(mus))),(0,0)))[:N]
