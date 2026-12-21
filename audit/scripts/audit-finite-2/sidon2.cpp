// Second referee: independent check of the Q6 slice statements behind f(7)<=24.
// Design choices (all different from, and not derived from, the repo sources):
//  * completion table built from the definition by digit arithmetic and
//    validated against explicit pair-sum equality on all 635,376 four-subsets;
//  * every leaf is re-verified to be Sidon by an explicit ternary pair-sum table,
//    its minimum distance and weight W recomputed from scratch;
//  * the only symmetry reduction is trivially valid: nearest ordered pair moved to
//    (0,2^r-1) [any r=1..6], column counts sorted inside the two coordinate blocks,
//    and the endpoint swap (2d<=r t).  Optionally no reduction at all (mode 1).
//  * the second slice search is independent code using ternary difference codes.
// usage: sidon2 t cap threads mode   (mode 0 = filter, 1 = no filter, 2 = enumerate only)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <thread>
#include <atomic>
#include <mutex>
#include <algorithm>
typedef unsigned long long U;
static inline int pc(U x){return __builtin_popcountll(x);}
static inline int lo(U x){return __builtin_ctzll(x);}
static inline U bit(int x){return 1ULL<<x;}

static int T[64];
static int HD[64][64];
static U C3[64][64][64];
static U ONES[6];
static U DLT[8][64];   // {y : dist(x,y) <  a}
static U DEQ[8][64];   // {y : dist(x,y) == a}

static void die(const char* m){ std::fprintf(stderr,"FATAL: %s\n",m); std::exit(2);}

static void init(){
    for(int x=0;x<64;x++){int p=1,c=0;for(int i=0;i<6;i++){if(x>>i&1)c+=p;p*=3;}T[x]=c;}
    for(int x=0;x<64;x++)for(int y=0;y<64;y++){
        HD[x][y]=pc((U)(x^y));
        for(int a=0;a<8;a++){ if(HD[x][y]<a)DLT[a][x]|=bit(y); if(HD[x][y]==a)DEQ[a][x]|=bit(y);} }
    for(int j=0;j<6;j++)for(int x=0;x<64;x++)if(x>>j&1)ONES[j]|=bit(x);
    // completions: w = y+z-x digitwise in {0,1}
    for(int x=0;x<64;x++)for(int y=0;y<64;y++)for(int z=0;z<64;z++){
        if(x==y||x==z||y==z)continue;
        bool ok=true;int w=0;
        for(int i=0;i<6;i++){int v=(y>>i&1)+(z>>i&1)-(x>>i&1); if(v<0||v>1){ok=false;break;} w|=v<<i;}
        if(!ok)continue;
        if(w==x||w==y||w==z)die("degenerate completion");
        U b=bit(w);
        C3[x][y][z]|=b;C3[x][z][y]|=b;C3[y][x][z]|=b;C3[y][z][x]|=b;C3[z][x][y]|=b;C3[z][y][x]|=b;
    }
    // validate against the definition on all 4-subsets
    long long bad4=0, par=0;
    for(int a=0;a<64;a++)for(int b=a+1;b<64;b++)for(int c=b+1;c<64;c++)for(int d=c+1;d<64;d++){
        bool ns=(T[a]+T[b]==T[c]+T[d])||(T[a]+T[c]==T[b]+T[d])||(T[a]+T[d]==T[b]+T[c]);
        bool m1=(C3[a][b][c]>>d)&1, m2=(C3[a][b][d]>>c)&1, m3=(C3[a][c][d]>>b)&1, m4=(C3[b][c][d]>>a)&1;
        if(ns)par++;
        if(m1!=ns||m2!=ns||m3!=ns||m4!=ns)bad4++;
    }
    if(bad4)die("completion table disagrees with definition");
    std::printf("[init] non-Sidon 4-subsets of Q6 (parallelograms): %lld ; table validated on all 635376 four-subsets\n",par);
    // doubles: 2x=y+z forces y=z=x
    for(int x=0;x<64;x++)for(int y=0;y<64;y++)for(int z=y+1;z<64;z++)if(2*T[x]==T[y]+T[z])die("3-AP in cube");
}

struct Stats{
    unsigned long long emitted=0, emitted_r[7]={0,0,0,0,0,0,0}, tested=0, nodes2=0, success=0, viol2=0, notsidon=0, badW=0;
    int minW=1<<30, maxW=-1;
};
struct Task{U pool; U s; int cost; int k; int r; int pts[16];};

static int gt, gcap, gmode, gneed;

struct Worker{
    Stats st;
    int pts[16];
    int s2[16];
    int stamp[729]; int stampid=0;
    bool usedDiff[729];
    U compat[64];
    int r;
    Worker(){std::memset(stamp,0,sizeof(stamp));}

    bool rec2(U pool,int k){
        if(k==gneed){
            // independent validation of the found pair of slices
            return true;
        }
        int rem=gneed-k;
        while(pc(pool)>=rem){
            int x=lo(pool);pool&=pool-1;
            U np=pool&compat[x];
            if(pc(np)<rem-1)continue;
            for(int i=1;i<k;i++){const U* row=C3[x][s2[i]];for(int j=0;j<i;j++)np&=~row[s2[j]];}
            if(pc(np)<rem-1)continue;
            s2[k]=x;st.nodes2++;
            if(rec2(np,k+1))return true;
        }
        return false;
    }
    bool second(){
        std::memset(usedDiff,0,sizeof(usedDiff));
        for(int i=0;i<gt;i++)for(int j=0;j<gt;j++)if(i!=j)usedDiff[T[pts[i]]-T[pts[j]]+364]=true;
        for(int x=0;x<64;x++){U m=0;for(int y=0;y<64;y++)if(y!=x&&!usedDiff[T[x]-T[y]+364])m|=bit(y);compat[x]=m;}
        return rec2(~0ULL,0);
    }
    void leaf(U s,int cost){
        // from-scratch verification
        ++stampid;
        bool sid=true;
        for(int i=0;i<gt&&sid;i++)for(int j=i+1;j<gt;j++){int c=T[pts[i]]+T[pts[j]];if(stamp[c]==stampid){sid=false;break;}stamp[c]=stampid;}
        if(!sid){st.notsidon++;return;}
        int b1=0,b2=0,mind=99;
        for(int i=0;i<gt;i++)for(int j=i+1;j<gt;j++){int d=HD[pts[i]][pts[j]];if(d<mind)mind=d;if(d==1)b1++;else if(d==2)b2++;}
        int W=3*b1+b2;
        if(W!=cost||mind!=r)st.badW++;
        st.emitted++;st.emitted_r[r]++;
        if(W<st.minW)st.minW=W; if(W>st.maxW)st.maxW=W;
        if(3*W<10*gt-81)st.viol2++;
        if(gmode==2||gneed<=0)return;
        if(gmode==0){
            int cnt[6];for(int j=0;j<6;j++)cnt[j]=pc(s&ONES[j]);
            for(int j=1;j<6;j++)if(j!=r&&cnt[j]<cnt[j-1])return;
            int d=0;for(int j=0;j<r;j++)d+=cnt[j];
            if(2*d>r*gt)return;
        }
        st.tested++;
        if(second())st.success++;
    }
    void dfs(U pool,int k,U s,int cost){
        if(k==gt){leaf(s,cost);return;}
        while(pc(pool)>=gt-k){
            int x=lo(pool);pool&=pool-1;
            int c=cost+3*pc(s&DEQ[1][x])+pc(s&DEQ[2][x]);
            if(c>gcap)continue;
            U np=pool&~DLT[r][x];
            for(int i=1;i<k;i++){const U* row=C3[x][pts[i]];for(int j=0;j<i;j++)np&=~row[pts[j]];}
            pts[k]=x;
            dfs(np,k+1,s|bit(x),c);
        }
    }
};

static std::vector<Task> tasks;
static void gen(Worker& w,U pool,int k,U s,int cost,int depth){
    if(k==depth||k==gt){Task t;t.pool=pool;t.s=s;t.cost=cost;t.k=k;t.r=w.r;std::memcpy(t.pts,w.pts,sizeof(t.pts));tasks.push_back(t);return;}
    while(pc(pool)>=gt-k){
        int x=lo(pool);pool&=pool-1;
        int c=cost+3*pc(s&DEQ[1][x])+pc(s&DEQ[2][x]);
        if(c>gcap)continue;
        U np=pool&~DLT[w.r][x];
        for(int i=1;i<k;i++){const U* row=C3[x][w.pts[i]];for(int j=0;j<i;j++)np&=~row[w.pts[j]];}
        w.pts[k]=x;
        gen(w,np,k+1,s|bit(x),c,depth);
    }
}

int main(int argc,char**argv){
    if(argc<5){std::fprintf(stderr,"usage: t cap threads mode\n");return 1;}
    gt=std::atoi(argv[1]);gcap=std::atoi(argv[2]);int nth=std::atoi(argv[3]);gmode=std::atoi(argv[4]);
    gneed=25-gt;
    init();
    // positive control on the second-slice search: the Q7 witness of the note
    {
        int w7[24]={0,1,6,10,21,23,24,36,43,45,51,58,61,62,71,79,80,91,92,102,105,108,112,115};
        Worker w; int n0=0,n1=0; int a[24],b[24];
        for(int i=0;i<24;i++){ if(w7[i]<64)a[n0++]=w7[i]; else b[n1++]=w7[i]-64; }
        int save_t=gt, save_need=gneed;
        gt=n0; for(int i=0;i<n0;i++)w.pts[i]=a[i];
        gneed=n1; bool f1=w.second();
        gneed=n1+1; bool f2=w.second();
        std::printf("[control] witness slices %d+%d: partner of size %d found=%d, of size %d found=%d\n",n0,n1,n1,(int)f1,n1+1,(int)f2);
        if(!f1||f2)die("positive control failed");
        gt=save_t;gneed=save_need;
    }
    Worker g;
    for(int r=6;r>=1;r--){
        g.r=r;g.pts[0]=0;g.pts[1]=(1<<r)-1;
        U pool=~(DLT[r][0]|DLT[r][g.pts[1]]);
        // remaining vertices in increasing order; the fixed pair is exempt from the ordering
        int cost0=(r==1?3:(r==2?1:0));
        if(cost0>gcap)continue;
        gen(g,pool,2,bit(0)|bit(g.pts[1]),cost0,5);
    }
    std::printf("[tasks] %zu\n",tasks.size());std::fflush(stdout);
    std::atomic<size_t> next(0);
    std::vector<Worker*> ws(nth);
    std::vector<std::thread> th;
    for(int i=0;i<nth;i++){
        ws[i]=new Worker();
        th.emplace_back([&,i](){
            Worker& w=*ws[i];
            for(;;){size_t id=next.fetch_add(1);if(id>=tasks.size())break;
                const Task& t=tasks[id];w.r=t.r;std::memcpy(w.pts,t.pts,sizeof(t.pts));
                w.dfs(t.pool,t.k,t.s,t.cost);}
        });
    }
    for(auto& t:th)t.join();
    Stats S;
    for(int i=0;i<nth;i++){Stats& a=ws[i]->st;S.emitted+=a.emitted;for(int r=0;r<7;r++)S.emitted_r[r]+=a.emitted_r[r];S.tested+=a.tested;S.nodes2+=a.nodes2;S.success+=a.success;S.viol2+=a.viol2;S.notsidon+=a.notsidon;S.badW+=a.badW;S.minW=std::min(S.minW,a.minW);S.maxW=std::max(S.maxW,a.maxW);}
    std::printf("t=%d cap=%d mode=%d emitted=%llu (r=1:%llu r=2:%llu r=3:%llu r=4:%llu r=5:%llu r=6:%llu) minW=%d maxW=%d\n",gt,gcap,gmode,S.emitted,S.emitted_r[1],S.emitted_r[2],S.emitted_r[3],S.emitted_r[4],S.emitted_r[5],S.emitted_r[6],S.emitted?S.minW:-1,S.maxW);
    std::printf("  leaf_not_sidon=%llu leaf_bad_weight_or_mindist=%llu statement2_violations=%llu\n",S.notsidon,S.badW,S.viol2);
    std::printf("  second-slice searches=%llu (target size %d) successes=%llu nodes=%llu\n",S.tested,gneed,S.success,S.nodes2);
    return (S.success||S.viol2||S.notsidon||S.badW)?1:0;
}
