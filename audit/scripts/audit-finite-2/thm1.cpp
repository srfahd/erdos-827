// Second referee: independent finite part of nine.md Theorem 1.
// Labels 0..8 are the ranks of the nine points.  A class is a linear set of triples.
// Step 1: all labelled classes of size 2..10 that pass the first sign test on their own
//         (monotone four-set signs + consistency of one-exchange comparisons), via 2-SAT/SCC.
//         Feasibility is hereditary, so infeasible classes are pruned in the DFS.
// Step 2: for each admissible size list, all families of pairwise disjoint feasible classes
//         whose doubly-covered six-sets are all 84.  Output them for the joint tests.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
typedef unsigned __int128 M;
static int T[84][3], NTR=0, tidx[9][9][9];
static int F4[126][4], NF=0, fidx[9][9][9][9];
static M inside[84], pairconf[84];
static inline int pc(M x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
// ---- 2-SAT
static const int NL=252;
static std::vector<int> adj[NL]; static std::vector<std::pair<int,int>> mono;
static int idxv[NL],low[NL],comp[NL],stk[NL],sp,cnt,nc; static bool on[NL];
static void tarjan(int v){
    idxv[v]=low[v]=cnt++; stk[sp++]=v; on[v]=true;
    for(int w:adj[v]){ if(idxv[w]<0){tarjan(w); if(low[w]<low[v])low[v]=low[w];} else if(on[w]&&idxv[w]<low[v])low[v]=idxv[w]; }
    if(low[v]==idxv[v]){ for(;;){int w=stk[--sp];on[w]=false;comp[w]=nc;if(w==v)break;} nc++; }
}
static unsigned long long calls=0;
static bool feasible(const int* cls,int n){
    calls++;
    for(int i=0;i<NL;i++)adj[i].clear();
    for(auto&e:mono)adj[e.first].push_back(e.second);
    int q[84]; for(int i=0;i<84;i++)q[i]=-1;
    for(int a=0;a<n;a++){
        const int* t=T[cls[a]];
        for(int x=0;x<3;x++){
            int i=t[x];
            for(int j=0;j<9;j++){
                if(j==t[0]||j==t[1]||j==t[2])continue;
                int u[3]={t[(x+1)%3],t[(x+2)%3],j}; std::sort(u,u+3);
                int d[4]={t[0],t[1],t[2],j}; std::sort(d,d+4);
                int l=2*fidx[d[0]][d[1]][d[2]][d[3]]+(i<j?0:1);
                int ui=tidx[u[0]][u[1]][u[2]];
                if(q[ui]<0)q[ui]=l;
                else{int l0=q[ui]; adj[l].push_back(l0);adj[l0].push_back(l);adj[l^1].push_back(l0^1);adj[l0^1].push_back(l^1);}
            }
        }
    }
    for(int i=0;i<NL;i++){idxv[i]=-1;on[i]=false;} sp=cnt=nc=0;
    for(int i=0;i<NL;i++)if(idxv[i]<0)tarjan(i);
    for(int v=0;v<NF;v++)if(comp[2*v]==comp[2*v+1])return false;
    return true;
}
struct Cls{M trip; M cov; unsigned char n; unsigned char t[10];};
static std::vector<Cls> feas[11]; static unsigned long long allcount[11];
static int cur[10];
static void rec(int start,M avail,M once,M twice,int n){
    for(int t=start;t<84;t++){
        if(!((avail>>t)&1))continue;
        cur[n]=t; allcount[n+1]++;
        if(!feasible(cur,n+1))continue;
        M o2=once|inside[t], t2=twice|(once&inside[t]);
        Cls c; c.trip=0; c.cov=t2; c.n=n+1; for(int i=0;i<=n;i++){c.t[i]=cur[i];c.trip|=(M)1<<cur[i];}
        feas[n+1].push_back(c);
        if(n+1<10)rec(t+1,avail&~pairconf[t],o2,t2,n+1);
    }
}
static void print(const Cls& c){for(int i=0;i<c.n;i++)std::printf("%d%d%d%s",T[c.t[i]][0],T[c.t[i]][1],T[c.t[i]][2],i+1<c.n?" ":"");}
int main(){
    for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int c=b+1;c<9;c++){T[NTR][0]=a;T[NTR][1]=b;T[NTR][2]=c;tidx[a][b][c]=NTR++;}
    for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int c=b+1;c<9;c++)for(int d=c+1;d<9;d++){F4[NF][0]=a;F4[NF][1]=b;F4[NF][2]=c;F4[NF][3]=d;fidx[a][b][c][d]=NF++;}
    for(int t=0;t<84;t++)for(int u=0;u<84;u++){
        int sh=0;for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(T[t][x]==T[u][y])sh++;
        if(sh>=2)pairconf[t]|=(M)1<<u;          // includes u==t
        if(sh==0)inside[t]|=(M)1<<u;            // six-set = complement of triple u contains t
    }
    for(int v=0;v<NF;v++)for(int k=0;k<4;k++){
        int x=F4[v][k]; if(x==8)continue; bool in=false; for(int m=0;m<4;m++)if(F4[v][m]==x+1)in=true; if(in)continue;
        int d[4]={F4[v][0],F4[v][1],F4[v][2],F4[v][3]}; d[k]=x+1; std::sort(d,d+4);
        int w=fidx[d[0]][d[1]][d[2]][d[3]];
        mono.push_back({2*v,2*w}); mono.push_back({2*w+1,2*v+1});
    }
    M ALL=(((M)1)<<84)-1;
    rec(0,ALL,0,0,0);
    int maxcov[11]={0};
    std::printf("size: labelled linear classes tried / feasible / max coverage among feasible\n");
    for(int n=1;n<=10;n++){for(auto&c:feas[n])maxcov[n]=std::max(maxcov[n],pc(c.cov));
        std::printf("  %2d: %10llu %8zu %3d\n",n,allcount[n],feas[n].size(),maxcov[n]);}
    std::printf("2-SAT calls %llu\n",calls);
    // size lists with cost <= 10 whose (feasible) maxima can reach 84
    std::vector<std::vector<int>> lists; std::vector<int> cl;
    struct G{static void go(int cost,int largest,int amount,std::vector<int>&cl,std::vector<std::vector<int>>&lists,int*maxcov){
        if(amount<=0&&!cl.empty())lists.push_back(cl);
        for(int h=2;h<=std::min(largest,cost+1)&&h<=10;h++){cl.push_back(h);go(cost-(h-1),h,amount-maxcov[h],cl,lists,maxcov);cl.pop_back();}}};
    G::go(10,10,84,cl,lists,maxcov);
    // keep only minimal lists (a list that already reaches 84 need not be extended, but extensions are also searched below for safety)
    std::printf("size lists with cost<=10 and sum of feasible maxima >=84:");
    for(auto&l:lists){std::printf(" (");for(size_t i=0;i<l.size();i++)std::printf("%d%s",l[i],i+1<l.size()?",":"");std::printf(")");}
    std::printf("\n");
    unsigned long long total=0;
    for(auto&l:lists){
        unsigned long long found=0;
        // generic DFS over classes of the listed sizes (nonincreasing), with coverage pruning
        std::vector<int> sel(l.size());
        struct S{static void go(const std::vector<int>&l,size_t pos,M trip,M cov,std::vector<int>&sel,unsigned long long&found,M ALL,int*maxcov){
            if(pos==l.size()){ if(cov==ALL){found++; std::printf("COVER");for(size_t i=0;i<l.size();i++){std::printf(" | ");print(feas[l[i]][sel[i]]);}std::printf("\n");} return; }
            int rest=0; for(size_t i=pos+1;i<l.size();i++)rest+=maxcov[l[i]];
            int need=84-pc(cov);
            const std::vector<Cls>& v=feas[l[pos]];
            size_t start=(pos>0&&l[pos]==l[pos-1])?sel[pos-1]+1:0;
            for(size_t i=start;i<v.size();i++){
                const Cls&c=v[i];
                if(c.trip&trip)continue;
                M nc=cov|c.cov; if(84-pc(nc)>rest)continue;
                (void)need; sel[pos]=i; go(l,pos+1,trip|c.trip,nc,sel,found,ALL,maxcov);
            }}};
        S::go(l,0,0,0,sel,found,ALL,maxcov);
        std::printf("list (");for(size_t i=0;i<l.size();i++)std::printf("%d%s",l[i],i+1<l.size()?",":"");std::printf("): covers by disjoint individually feasible classes = %llu\n",found);
        total+=found; std::fflush(stdout);
    }
    std::printf("total covers %llu\n",total);
    return 0;
}
