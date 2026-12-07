"""Reproducible advanced tests for all 25 textbook examples.

Independent expected results; fixed seed; exhaustive finite subdomains;
selected scale benchmarks; out-of-contract probes reported separately.
No network or judge submission. Existing notebooks and V1 are not rewritten.
"""
from pathlib import Path
from collections import Counter
from itertools import product, permutations, combinations
from fractions import Fraction
import ast, contextlib, io, json, math, os, random, string, sys, tempfile, time, tracemalloc
ROOT = Path(__file__).resolve().parent
SEED = 20261208
R = random.Random(SEED)
FILE_IO = {16:("word.in","word.out"),17:("revegetate.in","revegetate.out"),
           20:("citystate.in","citystate.out"),21:("lifeguards.in","lifeguards.out"),
           22:("skidesign.in","skidesign.out"),23:("baseball.in","baseball.out")}
def ls(a): return "\n".join(map(str,a))
def row(a): return " ".join(map(str,a))
def pref(a): return ls([len(a), *a])
def grid(a): return ls([row((len(a[0]),len(a))),*(row(x) for x in a)])
def batch(a): return ls(x[0] for x in a),ls(x[1] for x in a)
def ten(case): return batch([case]*10)
def word(i):
    s=""
    while True:
        s=chr(97+i%26)+s
        i=i//26-1
        if i<0: return s
def load(path):
    nb=json.loads(path.read_text())
    result={}
    for c in nb["cells"]:
        if c["cell_type"]!="code": continue
        s=c["source"]
        s="".join(s) if isinstance(s,list) else s
        if not s.startswith("V") or " = " not in s: continue
        t=ast.parse(s)
        a=t.body[0]
        if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name):
            name=a.targets[0].id
            if name[0]=="V" and name[1:].isdigit():
                result[name]=compile(ast.literal_eval(a.value),path.name+":"+name,"exec")
    assert result,path
    return result
def run(num,code,data):
    if num in FILE_IO:
        a,b=FILE_IO[num]
        old=Path.cwd()
        with tempfile.TemporaryDirectory() as d:
            try:
                os.chdir(d)
                Path(a).write_text(data+"\n")
                exec(code,{"__name__":"__main__"})
                return Path(b).read_text().strip()
            finally: os.chdir(old)
    it=iter(data.splitlines())
    out=io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(code,{"__name__":"__main__","input":lambda: next(it)})
    return out.getvalue().strip()
def equal(num,a,b):
    if num==2:
        try: return math.isclose(float(a),float(b),rel_tol=1e-10,abs_tol=1e-10)
        except ValueError: return False
    return a==str(b).strip()
def slot(q,counts):
    # Schedule payout by absolute per-machine play number, no reset counters.
    turns=[0,0,0]; n=0
    while q:
        j=n%3
        turns[j]+=1
        q-=1
        if (turns[j]+counts[j])%[35,100,10][j]==0:
            q+=[30,60,9][j]
        n+=1
    return f"Martha plays {n} times before going broke."
def playlist(ops):
    s=list("ABCDE")
    for b,k in ops:
        for _ in range(k):
            if b==1: s.append(s.pop(0))
            elif b==2: s.insert(0,s.pop())
            else: s[0],s[1]=s[1],s[0]
    return " ".join(s)
def playlist_case(ops):
    return ls([v for pair in [*ops,(4,1)] for v in pair]),playlist(ops)
def cups(s):
    p=[True,False,False]
    for c in s:
        i,j={"A":(0,1),"B":(1,2),"C":(0,2)}[c]
        p[i],p[j]=p[j],p[i]
    return s,str(p.index(True)+1)
def occupied(a,b):
    return ls([len(a),a,b]),str(len({i for i,c in enumerate(a) if c=="C"} & {i for i,c in enumerate(b) if c=="C"}))
def village(a):
    a2=sorted(a)
    return pref(a),str(float(min(Fraction(a2[i]-a2[i-2],2) for i in range(2,len(a2)))))
def school(n,proportions,cost=None):
    p=[Fraction(x) for x in proportions]
    assert sum(p)==1
    counts=[int(n*x) for x in p]
    if counts.count(max(counts))!=1: return None
    counts[counts.index(max(counts))]+=n-sum(counts)
    revenue=sum(x*y for x,y in zip(counts,[12,10,7,5]))
    if cost is None: cost=max(50,min(50000,(revenue+1)//2+R.choice([-1,0,1])))
    return ls([cost,row(proportions),n]),"YES" if 2*cost>revenue else "NO"
def baker(a):
    totals=[sum(r) for r in a]+[sum(a[i][j] for i in range(len(a))) for j in range(len(a[0]))]
    return grid(a),str(sum(x//13 for x in totals if x%13==0))
def card(deck):
    scores=[0,0]; out=[]
    for i,c in enumerate(deck):
        if c not in ("jack","queen","king","ace"): continue
        k=("jack","queen","king","ace").index(c)+1
        if i+k>=len(deck): continue
        if any(c2 in ("jack","queen","king","ace") for c2 in deck[i+1:i+k+1]): continue
        scores[i%2]+=k
        out.append(f'Player {"AB"[i%2]} scores {k} point(s).')
    return ls(deck),ls(out+[f"Player A: {scores[0]} point(s).",f"Player B: {scores[1]} point(s)."])
def boxes(a):
    # Exhaustive arrangement oracle; only tiny n.
    valid=any(list(p)==sorted(p) for order in permutations(a) for p in [tuple(x for b in order for x in b)])
    return ls([len(a),*(row([len(b),*b]) for b in a)]),"YES" if valid else "NO"
def essay(w,k):
    out=[]; i=0
    while i<len(w):
        j=i+1
        while j<len(w) and sum(map(len,w[i:j+1]))<=k: j+=1
        out.append(row(w[i:j]));i=j
    return ls([row([len(w),k]),row(w)]),ls(out)
def farm(n,edges):
    # Lexicographic DFS, independent of notebook's greedy implementation.
    adj={i:set() for i in range(n)}
    for a,b in edges: adj[a].add(b);adj[b].add(a)
    def dfs(p):
        i=len(p)
        if i==n: return p
        for c in "1234":
            if any(j<i and p[j]==c for j in adj[i]): continue
            t=dfs(p+c)
            if t is not None: return t
        return None
    return ls([row([n,len(edges)]),*(row([a+1,b+1]) for a,b in edges)]),dfs("")
def email(a):
    def canonical(s):
        left,right=s.lower().split("@")
        out=""
        for c in left:
            if c=="+": break
            if c!=".": out+=c
        return (out,right)
    return pref(a),str(len(set(map(canonical,a))))
def common(a,k):
    counts=Counter(a)
    suf="th" if k%100 in (11,12,13) else {1:"st",2:"nd",3:"rd"}.get(k%10,"th")
    words=[w for w in counts if sum(v>counts[w] for v in counts.values())==k-1]
    return ls([1,row([len(a),k]),*a]),ls([f"{k}{suf} most common word(s):",*words])
def cities(a):
    v=sum(x[:2]==t and y[:2]==s and s!=t for (x,s),(y,t) in combinations(a,2))
    return pref([row(x) for x in a]),str(v)
def life(a):
    v=max(len(set().union(*(set(range(s,e)) for j,(s,e) in enumerate(a) if j!=i))) for i in range(len(a)))
    return pref([row(x) for x in a]),str(v)
def ski(a):
    v=min(sum((h-lo)**2 if h<lo else (h-lo-17)**2 if h>lo+17 else 0 for h in a) for lo in range(84))
    return pref(a),str(v)
def baseball(a):
    return pref(a),str(sum(y-x<=z-y<=2*(y-x) for x,y,z in combinations(sorted(a),3)))
def scarf(a,queries):
    q=set(queries)
    v=max([0]+[j-i+1 for i in range(len(a)) for j in range(i,len(a)) if (a[i],a[j]) in q])
    return ls([row([len(a),len(queries)]),row(a),*(row(x) for x in queries)]),str(v)
def ribbon(n,a):
    paint=[False]*n
    for s,e in a:
        for i in range(s,e): paint[i]=True
    b=sum(paint)
    return ls([row([n,len(a)]),*(row(x) for x in a)]),row([n-b,b])
def random_case(num):
    ri=R.randint
    if num==1:
        a=[word(ri(0,1000)) for _ in range(ri(1,20))]
        while len(row(a))>80: a.pop()
        return row(a),str(len(a))
    if num==2:
        r,h=ri(1,100),ri(1,100)
        return ls([r,h]),str(math.pi*r*r*h/3)
    if num==3:
        a=[ri(0,100) for _ in range(6)]
        v=sum(x*y for x,y in zip(a[:3],[3,2,1]))-sum(x*y for x,y in zip(a[3:],[3,2,1]))
        return ls(a),"A" if v>0 else "B" if v<0 else "T"
    if num==4:
        a=[ri(0,9) for _ in range(4)]
        return ls(a),"ignore" if a[0]>=8 and a[3]>=8 and a[1]==a[2] else "answer"
    if num==5: return cups("".join(R.choices("ABC",k=ri(1,50))))
    if num==6:
        n=ri(1,100)
        return occupied("".join(R.choices("C.",k=n)),"".join(R.choices("C.",k=n)))
    if num==7:
        x,n=ri(1,100),ri(1,100); carry=0; usage=[]
        for _ in range(n):
            v=ri(0,carry+x);usage.append(v);carry+=x-v
        return ls([x,n,*usage]),str(carry+x)
    if num==8:
        q=ri(1,1000); c=[ri(0,34),ri(0,99),ri(0,9)]
        return ls([q,*c]),slot(q,c)
    if num==9: return playlist_case([(ri(1,3),ri(1,10)) for _ in range(ri(1,15))])
    if num==10:
        a=row(["".join(R.choices(string.ascii_lowercase,k=ri(1,7))) for _ in range(ri(1,6))])
        b="".join(c+"p"+c if c in "aeiou" else c for c in a)
        return (b,a) if len(b)<=100 else random_case(num)
    if num==11: return village(R.sample(range(-1000,1001),ri(3,100)))
    if num==12:
        a=[]
        while len(a)<10:
            cuts=sorted([0,100,*[ri(0,100) for _ in range(3)]])
            p=[f"{(b-a)/100:.2f}" for a,b in zip(cuts,cuts[1:])]
            c=school(ri(4,2000),p)
            if c is not None: a.append(c)
        return batch(a)
    if num==13:
        a=[]
        for _ in range(10):
            f,d=ri(4,10),ri(2,10)
            a.append(baker([[ri(1,13000) for _ in range(f)] for _ in range(d)]))
        return batch(a)
    if num==14:
        d=list(("two three four five six seven eight nine ten jack queen king ace".split())*4)
        R.shuffle(d);return card(d)
    if num==15:
        n=ri(1,5); a=[[ri(1,20) for _ in range(ri(1,5))] for _ in range(n)]
        if R.random()<.7: a=[sorted(b) for b in a]
        return boxes(a)
    if num==16:
        k=ri(1,80);a=["".join(R.choices(string.ascii_lowercase,k=ri(1,min(k,10)))) for _ in range(ri(1,100))]
        return essay(a,k)
    if num==17:
        n=ri(2,9);edges=[];degree=[0]*n
        pool=list(combinations(range(n),2));R.shuffle(pool)
        for a,b in pool:
            if len(edges)==0 or (R.random()<.35 and max(degree[a],degree[b])<3):
                edges.append((a,b));degree[a]+=1;degree[b]+=1
        return farm(n,edges)
    if num==18:
        cases=[]
        for _ in range(10):
            a=[]
            for _ in range(ri(1,30)):
                p=R.choice(["ab","a.b","AB","a.b+tag","abc","a.bc","abc+x","xyz"])
                a.append(p+"@"+R.choice(["example.com","EXAMPLE.COM","x.y","xy"]))
            cases.append(email(a))
        return batch(cases)
    if num==19:
        a=R.choices(["apple","pear","peach","plum","kiwi","melon"],k=ri(1,70))
        return common(a,ri(1,20))
    if num==20:
        a=[(R.choice(["MA","MI","PA","SC","WA"])+word(i).upper(),R.choice(["MA","MI","PA","SC","WA"])) for i in range(ri(1,40))]
        return cities(a)
    if num==21:
        p=R.sample(range(0,1001),2*ri(1,15))
        return life([tuple(sorted(p[i:i+2])) for i in range(0,len(p),2)])
    if num==22: return ski([ri(0,100) for _ in range(ri(1,80))])
    if num==23: return baseball(R.sample(range(1,200),ri(3,25)))
    if num==24: return scarf([ri(1,12) for _ in range(ri(1,30))],[(ri(1,15),ri(1,15)) for _ in range(ri(1,20))])
    if num==25:
        n=ri(1,100)
        return ribbon(n,[tuple(sorted(R.sample(range(n+1),2))) for _ in range(ri(1,30))])
    raise ValueError(num)

def exhaustive(num):
    if num==3:
        for a in product(range(2),repeat=6):
            x=sum(v*w for v,w in zip(a[:3],[3,2,1]));y=sum(v*w for v,w in zip(a[3:],[3,2,1]))
            yield ls(a),"A" if x>y else "B" if x<y else "T"
    if num==4:
        for a in product(range(10),repeat=4):
            yield ls(a),"ignore" if a[0]>=8 and a[3]>=8 and a[1]==a[2] else "answer"
    if num==5:
        for n in range(1,6):
            for a in product("ABC",repeat=n): yield cups("".join(a))
    if num==6:
        for n in range(1,5):
            for a in product("C.",repeat=n):
                for b in product("C.",repeat=n): yield occupied("".join(a),"".join(b))
    if num==9:
        choices=list(product(range(1,4),range(1,11)))
        for a in product(choices,repeat=2): yield playlist_case(list(a))
    if num==10:
        for n in range(1,5):
            for a in product("apbe",repeat=n):
                s="".join(a);yield "".join(c+"p"+c if c in "aeiou" else c for c in s),s
    if num==11:
        for a in combinations(range(-3,4),3): yield village(list(reversed(a)))
    if num==15:
        for a in product([[1],[2],[1,2],[2,1],[2,2]],repeat=3): yield boxes(list(a))
    if num==22:
        for a in product((0,17,18,100),repeat=3): yield ski(a)
    if num==23:
        for a in combinations(range(1,11),3): yield baseball(list(reversed(a)))
    if num==25:
        a=list(combinations(range(6),2))
        for b in product(a,repeat=2): yield ribbon(5,list(b))

def stress(num):
    # Explicit scale cases, known expected outputs or independent cheap formulas.
    # No intentionally cubic/quadratic baseline is run at unsafe maximum sizes.
    if num==1: yield "80 characters","a "*39+"aa","40",None
    if num==2: yield "r=h=100","100\n100",str(math.pi*100**3/3),None
    if num==3: yield "all counts 100","100\n"*5+"100","T",None
    if num==5: yield "50 swaps",*cups("ABC"*16+"AB"),None
    if num==6: yield "n=100",*occupied("C"*100,"C"*100),None
    if num==7: yield "100 months",ls([100,100,*([0]*100)]),"10100",None
    if num==8: yield "1000 quarters",ls([1000,34,99,9]),slot(1000,[34,99,9]),None
    if num==10: yield "100 chars","b"*100,"b"*100,None
    if num==11: yield "100 villages",*village(list(range(100,0,-1))),None
    if num==12: yield "2000 students",*ten(school(2000,["0.60","0.20","0.15","0.05"],50000)),None
    if num==13:
        n=130;d=4745
        big=(ls([row([n,d]),*([row([13]*n)]*d)]),str(2*n*d))
        yield "130 x 4745, nine small datasets",*batch([big]+[baker([[1]*4]*2)]*9),None
    if num==15:
        yield "100 boxes x 100 figures",ls([100,*([row([100,*([1]*100)])]*100)]),"YES",None
    if num==16: yield "100 words",*essay(["abcdefgh"]*100,80),None
    if num==17:
        yield "100 pastures, 99 edges",ls(["100 99",*(f"{i} {i+1}" for i in range(1,100))]),"12"*50,None
    if num==18:
        for n in (1000,3000,100000):
            a=(pref([word(i)+"@example.com" for i in range(n)]),str(n))
            yield f"{n} distinct addresses",*batch([a]+[email(["a@b"])]*9),None if n<100000 else {"V1"}
    if num==19: yield "1000 words",*common([word(i) for i in range(1000)],1),None
    if num==20:
        n=200000
        a=pref(["MA"+word(i).upper()+" MI" if i%2==0 else "MI"+word(i).upper()+" MA" for i in range(n)])
        yield "200000 cities",a,str((n//2)**2),None
    if num==21:
        for n in (30,100):
            a=[(i,1000-i) for i in range(n)]
            yield f"{n} nested intervals",pref([row(x) for x in a]),"1000",None
    if num==22: yield "1000 hills",*ski([0,100]*500),None
    if num==23:
        # Evenly spaced cows; independent count by gap d, not candidate search.
        for n in (50,200,1000):
            expected=sum(max(0,n-d-e) for d in range(1,n) for e in range(d,min(2*d,n-1)+1))
            yield f"{n} equally spaced cows",pref(range(1,n+1)),str(expected),None if n<200 else {"V1","V2"}
    if num==24:
        for n in (1000,100000):
            yield f"{n} colors and queries",ls([row([n,n]),row([1]*n),*(["1 1"]*n)]),str(n),None
    if num==25:
        for n in (1000,100000):
            yield f"{n} strokes",ls([row([n,n]),*(f"{i} {i+1}" for i in range(n))]),row([0,n]),None

INVALID={1:"",2:"-1\n2",3:"1\n2",4:"8\n1\n1\n12",5:"X",6:"3\nCCC\nC",7:"10\n1\n100",8:"-1\n0\n0\n0",9:"4",10:"a",11:"2\n1\n2",12:"50\n0.5 0.5\n9",13:"4 2\n1 2",14:"ace",15:"1\n0",16:"1 2\nabcdef",17:"2 1\n1 1",18:"1\ninvalid",19:"1\n1 0\na",20:"1\nABC",21:"0",22:"1\n101",23:"3\n1\n1\n2",24:"3 1\n1 2\n1 2",25:"10 1\n8 3"}
def main():
    paths=sorted(p for p in ROOT.glob("Chapter_*/*.ipynb") if p.name[:2].isdigit())
    assert len(paths)==25
    results=[]; failures=[]
    for path in paths:
        num=int(path.name[:2]); codes=load(path)
        stats={"problem":num,"versions":len(codes),"random":0,"exhaustive":0,"regression":0,"checks":0,"failed":0,"xfail":0,"stress":[],"invalid":{}}
        def test(kind,idx,data,expected):
            stats[kind]+=1
            for v,code in codes.items():
                stats["checks"]+=1
                try:
                    actual=run(num,code,data)
                    if num==12 and kind=="regression" and v in {"V1","V2","V3","V4","V5"}:
                        # Only the exact documented counterexample is an expected failure.
                        assert actual=="\n".join(["NO"]*10), f"Legacy behavior changed: {actual!r}"
                        assert not equal(num,actual,expected)
                        stats["xfail"]+=1
                        continue
                    if not equal(num,actual,expected): raise AssertionError(f"expected {str(expected)[:150]!r}; got {actual[:150]!r}")
                except Exception as e:
                    stats["failed"]+=1
                    # Preserve reproducible counterexamples (first five per problem).
                    if sum(x["problem"]==num for x in failures)<5:
                        failures.append({"problem":num,"kind":kind,"index":idx,"version":v,"data":data[:4000],"expected":str(expected)[:1000],"error":str(e)})
        for i in range(50):
            test("random",i,*random_case(num))
        for i,c in enumerate(exhaustive(num)): test("exhaustive",i,*c)
        if num==12: test("regression",0,*ten(school(100,["0.60","0.29","0.10","0.01"],543)))
        for label,data,expected,skip in stress(num):
            for v,code in codes.items():
                if skip and v in skip:
                    stats["stress"].append({"case":label,"version":v,"status":"SKIP_SLOW_BASELINE"})
                    continue
                try:
                    start=time.perf_counter();actual=run(num,code,data);seconds=time.perf_counter()-start
                    assert equal(num,actual,expected),f"expected {str(expected)[:100]}, got {actual[:100]}"
                    # Memory measured in a separate execution (tracing alters speed).
                    tracemalloc.start()
                    run(num,code,data)
                    _,peak=tracemalloc.get_traced_memory()
                    tracemalloc.stop()
                    stats["stress"].append({"case":label,"version":v,"status":"PASS","seconds":round(seconds,6),"peak_python_bytes":peak})
                except Exception as e:
                    tracemalloc.stop()
                    stats["failed"]+=1
                    stats["stress"].append({"case":label,"version":v,"status":"FAIL","error":str(e)})
        # Invalid inputs are deliberately not assertions under the judge contract.
        for v,code in codes.items():
            try: stats["invalid"][v]={"behavior":"returned","output":run(num,code,INVALID[num])[:100]}
            except Exception as e: stats["invalid"][v]={"behavior":"exception","type":type(e).__name__}
        results.append(stats)
        print("PROBLEM "+json.dumps(stats,ensure_ascii=False),flush=True)
    summary={"seed":SEED,"problems":len(results),"random":sum(x["random"] for x in results),"exhaustive":sum(x["exhaustive"] for x in results),"checks":sum(x["checks"] for x in results),"regression":sum(x["regression"] for x in results),"xfail":sum(x["xfail"] for x in results),"failed":sum(x["failed"] for x in results),"stress_pass":sum(t["status"]=="PASS" for x in results for t in x["stress"]),"stress_skipped":sum(t["status"].startswith("SKIP") for x in results for t in x["stress"]),"invalid_probes":sum(len(x["invalid"]) for x in results)}
    print("ADVANCED_SUMMARY "+json.dumps(summary),flush=True)
    for f in failures: print("COUNTEREXAMPLE "+json.dumps(f),flush=True)
    (ROOT/"advanced_validation_results.json").write_text(json.dumps({"summary":summary,"problems":results,"counterexamples":failures},indent=2),encoding="utf-8")
    sys.exit(1 if summary["failed"] or summary["xfail"]!=5 else 0)
if __name__=="__main__": main()
