// Second referee: labelled enumeration of all linear triple systems on 9 labels
// (no pair in two triples).  For each size b: number of systems, maximum number of
// six-sets containing at least two triples, number of systems covering all 84 six-sets.
// Also: for 8 labels the function h(s) of hyperbola.md section 6, and the largest b
// for which some system has an 'ordinary pair in every >=4-subset' is not tested here.
#include <cstdio>
#include <vector>
typedef unsigned __int128 M;
static int n; static std::vector<int> ta,tb,tc; static std::vector<M> conflict, inside; static int NT;
static unsigned long long cnt[16], full[16]; static int best[16];
static inline int pc(M x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
static void dfs(int start,M avail,M once,M twice,int b){
    cnt[b]++; int c=pc(twice); if(c>best[b])best[b]=c; if(c==NT)full[b]++;
    for(int t=start;t<NT;t++){
        if(!((avail>>t)&1))continue;
        dfs(t+1,avail&~conflict[t],once|inside[t],twice|(once&inside[t]),b+1);
    }
}
int main(int argc,char**argv){
    for(n=8;n<=9;n++){
        ta.clear();tb.clear();tc.clear();
        for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){ta.push_back(a);tb.push_back(b);tc.push_back(c);}
        NT=ta.size(); conflict.assign(NT,0); inside.assign(NT,0);
        // for n=9 a six-set is the complement of a triple o; it contains t iff t,o disjoint.
        // for n=8 a six-set is the complement of a pair; index pairs 0..27.
        std::vector<int> pa,pb; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){pa.push_back(a);pb.push_back(b);}
        int NS = (n==9)?NT:(int)pa.size();
        for(int t=0;t<NT;t++){
            for(int u=0;u<NT;u++){int sh=(ta[t]==ta[u])+(ta[t]==tb[u])+(ta[t]==tc[u])+(tb[t]==ta[u])+(tb[t]==tb[u])+(tb[t]==tc[u])+(tc[t]==ta[u])+(tc[t]==tb[u])+(tc[t]==tc[u]);
                if(sh>=2)conflict[t]|=(M)1<<u;}
            for(int o=0;o<NS;o++){
                bool disj;
                if(n==9)disj=!(ta[t]==ta[o]||ta[t]==tb[o]||ta[t]==tc[o]||tb[t]==ta[o]||tb[t]==tb[o]||tb[t]==tc[o]||tc[t]==ta[o]||tc[t]==tb[o]||tc[t]==tc[o]);
                else disj=!(ta[t]==pa[o]||ta[t]==pb[o]||tb[t]==pa[o]||tb[t]==pb[o]||tc[t]==pa[o]||tc[t]==pb[o]);
                if(disj)inside[t]|=(M)1<<o;}
        }
        for(int i=0;i<16;i++){cnt[i]=full[i]=0;best[i]=-1;}
        int saveNT=NT; M all=(((M)1)<<NT)-1;
        // count 'full' against the number of six-sets NS
        NT=saveNT;
        // temporarily use NS for the full test
        struct R{static void run(int start,M avail,M once,M twice,int b,int NS){
            cnt[b]++; int c=pc(twice); if(c>best[b])best[b]=c; if(c==NS)full[b]++;
            for(int t=start;t<NT;t++){ if(!((avail>>t)&1))continue;
                run(t+1,avail&~conflict[t],once|inside[t],twice|(once&inside[t]),b+1,NS);} }};
        R::run(0,all,0,0,0,NS);
        std::printf("n=%d labels, %d triples, %d six-sets\n",n,NT,NS);
        unsigned long long tot=0;
        for(int b=1;b<16;b++)if(cnt[b]){tot+=cnt[b];std::printf("  b=%2d systems=%10llu max six-sets with >=2 triples=%3d systems covering all=%llu\n",b,cnt[b],best[b],full[b]);}
        std::printf("  total labelled linear systems (b>=1): %llu\n",tot);
    }
    return 0;
}
