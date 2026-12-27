import os, sys, random, math
sys.setrecursionlimit(10000)
def solve_one(U, sets):
    full=(1<<U)-1
    masks=list({m for m in sets if m})
    if not masks: return -1 if U else 0
    union=0
    for m in masks: union|=m
    if union!=full: return -1
    masks.sort(key=lambda m:-m.bit_count())
    keep=[]
    for m in masks:
        if any(m|k==k for k in keep): continue
        keep.append(m)
    masks=keep
    cover=[[] for _ in range(U)]
    for m in masks:
        mm=m
        while mm:
            b=mm&-mm; cover[b.bit_length()-1].append(m); mm^=b
    kill=[0]*U
    for e in range(U):
        k=0
        for m in cover[e]: k|=m
        kill[e]=k
    # redundant elements: e redundant if exists f!=e with cover[f] subset of cover[e] (sets covering f all cover e)
    # then covering f automatically covers e; drop e from universe mask mapping
    # Represent unc only over non-redundant; masks unchanged (bits of redundant ignored by masking unc)
    cover_sets=[set(cover[e]) for e in range(U)]
    redundant=0
    changed=True
    while changed:
        changed=False
        for e in range(U):
            if redundant>>e & 1: continue
            for f in range(U):
                if f!=e and not (redundant>>f & 1) and cover_sets[f]<=cover_sets[e]:
                    redundant|=1<<e; changed=True; break
    full_r=full & ~redundant
    # greedy ub on full_r
    rng=random.Random(7); best=[10**9]
    for trial in range(8):
        unc=full_r; cnt=0
        if trial: rng.shuffle(masks)
        while unc:
            bm=max(masks,key=lambda m:(m&unc).bit_count()); unc&=~bm; cnt+=1
        best[0]=min(best[0],cnt)
    maxcov=max((m&full_r).bit_count() for m in masks)
    if best[0] <= -(-full_r.bit_count()//maxcov):
        return best[0]
    memo={}
    def search(unc,chosen):
        if not unc:
            if chosen<best[0]: best[0]=chosen
            return
        if chosen>=best[0]: return
        seen=memo.get(unc)
        if seen is not None and seen<=chosen: return
        memo[unc]=chosen
        if chosen + -(-unc.bit_count()//maxcov) >= best[0]: return
        rest=unc; pack=0
        while rest:
            b=rest&-rest; e=b.bit_length()-1
            pack+=1
            if chosen+pack>=best[0]: return
            rest&=~kill[e]
        mm=unc; pick=None
        while mm:
            b=mm&-mm; e=b.bit_length()-1
            cands=[m for m in cover[e] if m&unc]
            if pick is None or len(cands)<len(pick):
                pick=cands
                if len(cands)<=1: break
            mm^=b
        # dominance among candidates wrt unc
        pick.sort(key=lambda m:-(m&unc).bit_count())
        cand=[]
        for m in pick:
            mm2=m&unc
            if any(mm2|k==k for k in cand): continue
            cand.append(mm2)
        for mm2 in cand:
            search(unc&~mm2, chosen+1)
    search(full_r,0)
    return best[0]
def run(data):
    if not data: return ""
    it=iter(data); t=next(it); out=[]
    for _ in range(t):
        U=next(it); M=next(it); sets=[]
        for _ in range(M):
            k=next(it); m=0
            for _ in range(k): m|=1<<next(it)
            sets.append(m)
        out.append(str(solve_one(U,sets)))
    return "\n".join(out)+"\n"
def main():
    in_dir=os.environ.get("MAKEFUN_INPUT_DIR","/input"); out_dir=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    files=[f for f in os.listdir(in_dir) if f.endswith(".in")] if os.path.isdir(in_dir) else []
    if files:
        os.makedirs(out_dir,exist_ok=True)
        for f in files:
            data=list(map(int,open(os.path.join(in_dir,f),'rb').read().split()))
            open(os.path.join(out_dir,f[:-3]+".out"),"w").write(run(data))
    else:
        sys.stdout.write(run(list(map(int,sys.stdin.buffer.read().split()))))
if __name__=="__main__": main()
