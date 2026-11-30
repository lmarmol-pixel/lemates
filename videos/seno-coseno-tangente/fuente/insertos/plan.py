SP=1.15;LEAD=0.25;TAIL=0.35
SEGS=[[0.0,30.62],[31.15,60.1],[60.80,69.55],[70.30,82.20],[82.75,88.45]]
NFR=[round((LEAD+(b-a)/SP+TAIL)*30) for a,b in SEGS]
CUT_O=[30.45,53.475,56.40,66.835,76.14]
CUTF=[round(o/SP*30) for o in CUT_O]
ORIG_N=2202
def remap_video_t(t):  # original video seconds -> new video seconds
    f=t*30; add=0
    for c,n in zip(CUTF,NFR):
        if f>=c: add+=n
    return t+add/30
TOTAL_F=ORIG_N+sum(NFR)
