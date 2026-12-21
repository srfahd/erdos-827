// Referee's from-scratch check of the Q6 / Q7 Sidon claims (cubes67.md).
// Independent design:
//  * vertices of Q6 are 0..63; vector sums/differences are encoded through the
//    ternary code T3 (no carries), NOT through xor formulas;
//  * first slices are enumerated with the nearest-pair normalisation only;
//  * isomorph rejection is done with a genuine canonical form (minimum image
//    over all cube symmetries sending an ordered nearest pair to (0,2^r-1)),
//    so NO heuristic filter is trusted; orbit sizes are verified by
//    orbit-stabiliser counting;
//  * the second slice search keeps an explicit bitset of pair sums.
// The note's own filter `normalized` is ported verbatim only to test it:
// we check that every orbit contains at least one set accepted by it.
//
// usage: audit_sidon t cap [threads] [mode]
//   mode 0: orbit mode (default); mode 1: no symmetry at all (every emitted set searched)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <thread>
#include <mutex>
#include <atomic>
#include <unordered_map>
#include <algorithm>

typedef uint64_t U;
static inline int pc(U x){ return __builtin_popcountll(x); }
static inline int lo(U x){ return __builtin_ctzll(x); }
static inline U B(int i){ return 1ULL<<i; }

static int T3[64];
static const int OFF = 800;
static int INV[3200];
static int HD[64][64];
static U NEARLT[8][64];
static U COMP[64][64][64];
static uint8_t PERM[720][64];
static int NPERM = 0;
static std::vector<int> BLOCKPERMS[7];
static int QH[64];          // a permutation index sending supp(h) onto {0..|h|-1}
static U ONES[6];
static int FACT[8]={1,1,2,6,24,120,720,5040};

static void die(const char* m){ fprintf(stderr,"FATAL: %s\n",m); fflush(stderr); abort(); }

static void init(){
  for(int x=0;x<64;x++){ int v=0,p=1; for(int i=0;i<6;i++){ if((x>>i)&1) v+=p; p*=3; } T3[x]=v; }
  for(int i=0;i<3200;i++) INV[i]=-1;
  for(int x=0;x<64;x++) INV[T3[x]+OFF]=x;
  for(int x=0;x<64;x++) for(int j=0;j<6;j++) if((x>>j)&1) ONES[j]|=B(x);
  for(int x=0;x<64;x++) for(int y=0;y<64;y++){
    int d=0; for(int i=0;i<6;i++) if(((x>>i)&1)!=((y>>i)&1)) d++;
    HD[x][y]=d; for(int a=d+1;a<8;a++) NEARLT[a][x]|=B(y);
  }
  long ncomp=0;
  for(int x=0;x<64;x++)for(int a=0;a<64;a++)for(int b=0;b<64;b++){
    COMP[x][a][b]=0;
    if(x==a||x==b||a==b) continue;
    int cand[3]={T3[a]+T3[b]-T3[x], T3[x]+T3[b]-T3[a], T3[x]+T3[a]-T3[b]};
    for(int j=0;j<3;j++){
      int v=cand[j]+OFF; if(v<0||v>=3200) die("range");
      int w=INV[v];
      if(w>=0){ if(w==x||w==a||w==b) die("degenerate completion"); COMP[x][a][b]|=B(w); }
    }
    if(COMP[x][a][b]){ if(pc(COMP[x][a][b])!=1) die("two completions"); if(x<a&&a<b) ncomp++; }
  }
  fprintf(stderr,"[init] unordered triples of Q6 with a parallelogram completion: %ld\n",ncomp);
  int p[6]={0,1,2,3,4,5};
  do{
    for(int v=0;v<64;v++){ int w=0; for(int i=0;i<6;i++) if((v>>i)&1) w|=1<<p[i]; PERM[NPERM][v]=(uint8_t)w; }
    for(int r=1;r<=6;r++){ bool ok=true; for(int i=0;i<r;i++) if(p[i]>=r) ok=false; if(ok) BLOCKPERMS[r].push_back(NPERM); }
    NPERM++;
  }while(std::next_permutation(p,p+6));
  if(NPERM!=720) die("perm count");
  for(int r=1;r<=6;r++) if((int)BLOCKPERMS[r].size()!=FACT[r]*FACT[6-r]) die("block perm count");
  for(int h=0;h<64;h++){
    int r=pc((U)h); QH[h]=-1;
    for(int q=0;q<720;q++){ if(PERM[q][h]==(1<<r)-1){ QH[h]=q; break; } }
    if(QH[h]<0) die("QH");
  }
}

// ---------------- orbit bookkeeping ----------------
struct Orb { uint32_t count; uint16_t onp; uint16_t stab; uint8_t noteAcc; uint8_t myAcc; uint8_t r; uint8_t result; };
static const int NSH=4096;
static std::unordered_map<U,Orb> SH[NSH];
static std::mutex SHM[NSH];

struct Par { int t, cap, mode; };
static Par P;

struct Stat {
  U emitted=0, noteAccepted=0, myAccepted=0, searches=0, successes=0, nodes2=0, stmt2viol=0, leafSidonFail=0;
  U emittedR[7]={0,0,0,0,0,0,0};
  int minW=1000, maxW=-1;
};

// ---- port of the note's `normalized` (experiments/cubes67.cpp), only to TEST it ----
static bool note_normalized(U s,int r,int t){
  int cnt[6];
  for(int j=0;j<6;j++){
    cnt[j]=pc(s&ONES[j]);
    if(j&&j!=r&&cnt[j]<cnt[j-1])return false;
  }
  int d=cnt[0]+(r==2?cnt[1]:0);
  if(2*d>r*t)return false;
  U score[6]={0,0,0,0,0,0};
  for(U a=s;a;a&=a-1){
    int x=lo(a);
    for(int j=0;j<6;j++)if(x&(1<<j))score[j]+=1ULL<<(4*pc((U)x));
  }
  for(int j=1;j<6;j++)
    if(j!=r&&cnt[j]==cnt[j-1]&&score[j]<score[j-1])return false;
  for(U a=s;a;a&=a-1){
    int x=lo(a),delta=0;
    for(int j=0;j<6;j++)if(x&(1<<j))delta+=t-2*cnt[j];
    for(U b=s;b;b&=b-1){
      int y=lo(b);
      if(pc((U)(x^y))!=r)continue;
      int z=0;
      for(int j=0;j<6;j++)if((x^y)&(1<<j))
        z+=(x&(1<<j))? t-cnt[j]:cnt[j];
      if(z<d||(z==d&&delta<0))return false;
    }
  }
  return true;
}

// ---- referee's own (weaker, simpler) filter, also only tested for completeness ----
static bool my_filter(U s,int r,int t){
  int cnt[6];
  for(int j=0;j<6;j++) cnt[j]=pc(s&ONES[j]);
  for(int j=1;j<6;j++) if(j!=r && cnt[j]<cnt[j-1]) return false;
  for(U a=s;a;a&=a-1){
    int x=lo(a);
    // is x an endpoint of a nearest pair?
    U at=0; for(U b=s;b;b&=b-1){ int y=lo(b); if(HD[x][y]==r){ at=1; break; } }
    if(!at) continue;
    int delta=0; for(int j=0;j<6;j++) if(x&(1<<j)) delta+=t-2*cnt[j];
    if(delta<0) return false;
  }
  return true;
}

// ---- second slice search: explicit pair-sum bitset ----
struct S2 {
  int need; int c[16]; U compat[64]; U sums[12]; U nodes;
};
static bool search2(S2& st,U pool,int k){
  int need=st.need-k;
  if(need==0) return true;
  while(pc(pool)>=need){
    int x=lo(pool); pool&=pool-1;
    st.nodes++;
    // Sidon test of {c_0..c_{k-1},x}: all sums x+c_i and 2x must be new
    bool ok=true; int added[17]; int na=0;
    int s0=2*T3[x];
    if(st.sums[s0>>6]>>(s0&63)&1) ok=false;
    for(int i=0;i<k&&ok;i++){ int s=T3[x]+T3[st.c[i]]; if(st.sums[s>>6]>>(s&63)&1) ok=false; }
    if(!ok) continue;
    U np=pool&st.compat[x];
    if(pc(np)<need-1) continue;
    added[na++]=s0; st.sums[s0>>6]|=B(s0&63);
    for(int i=0;i<k;i++){ int s=T3[x]+T3[st.c[i]]; added[na++]=s; st.sums[s>>6]|=B(s&63); }
    st.c[k]=x;
    bool res=search2(st,np,k+1);
    for(int i=0;i<na;i++) st.sums[added[i]>>6]&=~B(added[i]&63);
    if(res) return true;
  }
  return false;
}
static bool second_slice(U s,int need,U& nodes,int* out=nullptr){
  static thread_local S2 st;
  U dif[24]; memset(dif,0,sizeof dif);
  for(U a=s;a;a&=a-1)for(U b=s;b;b&=b-1){ int x=lo(a),y=lo(b); if(x==y) continue; int d=T3[x]-T3[y]+728; dif[d>>6]|=B(d&63); }
  for(int x=0;x<64;x++){ U m=0; for(int y=0;y<64;y++){ if(x==y) continue; int d=T3[x]-T3[y]+728; if(!((dif[d>>6]>>(d&63))&1)) m|=B(y); } st.compat[x]=m; }
  memset(st.sums,0,sizeof st.sums); st.need=need; st.nodes=0;
  bool res=search2(st,~0ULL,0);
  nodes+=st.nodes;
  if(res&&out) for(int i=0;i<need;i++) out[i]=st.c[i];
  return res;
}

// ---- canonical form ----
// returns canonical mask; sets onp (#ordered nearest pairs) and stab (|Stab(S)|)
static U canon(U s,int r,int t,int& onp,int& stab){
  int el[16]; int n=0; for(U a=s;a;a&=a-1) el[n++]=lo(a);
  int cnt[6]; for(int j=0;j<6;j++) cnt[j]=pc(s&ONES[j]);
  // invariant key of an ordered nearest pair (x,y): (z, total weight after translation by x)
  long bestKey=-1; onp=0;
  static thread_local std::vector<std::pair<int,int>> prs; prs.clear();
  for(int i=0;i<n;i++){
    int x=el[i]; int tw=0; // total weight after xor x
    int base=0; for(int j=0;j<6;j++) base+=cnt[j];
    int delta=0; for(int j=0;j<6;j++) if(x&(1<<j)) delta+=t-2*cnt[j];
    tw=base+delta;
    for(int k=0;k<n;k++){
      int y=el[k]; if(HD[x][y]!=r) continue;
      onp++;
      int z=0; for(int j=0;j<6;j++) if((x^y)&(1<<j)) z+=(x&(1<<j))? t-cnt[j]:cnt[j];
      long key=(long)z*1000+tw;
      if(bestKey<0||key<bestKey){ bestKey=key; prs.clear(); }
      if(key==bestKey) prs.push_back({x,y});
    }
  }
  U best=~0ULL; stab=0;
  const std::vector<int>& bp=BLOCKPERMS[r];
  for(auto& pr:prs){
    int x=pr.first,y=pr.second; int q=QH[x^y];
    uint8_t u[16]; for(int i=0;i<n;i++) u[i]=PERM[q][el[i]^x];
    for(int p:bp){
      U m=0; const uint8_t* pp=PERM[p];
      for(int i=0;i<n;i++) m|=B(pp[u[i]]);
      if(m<best){ best=m; stab=1; }
      else if(m==best) stab++;
    }
  }
  return best;
}

// ---------------- first slice DFS ----------------
struct Task { int r; int k; int c[16]; U pool; U smask; int cost; };

struct Ctx { Stat st; int c[16]; int r; };

static bool is_sidon_direct(const int* c,int n){
  U sums[12]; memset(sums,0,sizeof sums);
  for(int i=0;i<n;i++)for(int j=0;j<=i;j++){ int s=T3[c[i]]+T3[c[j]]; if((sums[s>>6]>>(s&63))&1) return false; sums[s>>6]|=B(s&63); }
  return true;
}

static void leaf(Ctx& cx,U s,int cost){
  Stat& st=cx.st; int t=P.t, r=cx.r;
  st.emitted++; st.emittedR[r]++;
  if(cost<st.minW) st.minW=cost; if(cost>st.maxW) st.maxW=cost;
  if(3*cost<10*t-81) st.stmt2viol++;
  if(!is_sidon_direct(cx.c,t)) st.leafSidonFail++;
  if(t<13||t>15) return;
  bool na=(r<=2)&&note_normalized(s,r,t); if(na) st.noteAccepted++;
  bool ma=my_filter(s,r,t); if(ma) st.myAccepted++;
  if(P.mode==1){
    st.searches++;
    if(second_slice(s,25-t,st.nodes2)) st.successes++;
    return;
  }
  int onp,stab; U cf=canon(s,r,t,onp,stab);
  int sh=(int)((cf*0x9E3779B97F4A7C15ULL)>>52);
  bool owner=false;
  {
    std::lock_guard<std::mutex> g(SHM[sh]);
    auto it=SH[sh].find(cf);
    if(it==SH[sh].end()){
      Orb o; o.count=1; o.onp=(uint16_t)onp; o.stab=(uint16_t)stab; o.noteAcc=na; o.myAcc=ma; o.r=(uint8_t)r; o.result=2;
      SH[sh].emplace(cf,o); owner=true;
    } else {
      Orb& o=it->second; o.count++; o.noteAcc|=na; o.myAcc|=ma;
      if(o.onp!=onp||o.stab!=stab||o.r!=r) die("orbit invariant mismatch");
    }
  }
  if(owner){
    st.searches++;
    bool res=second_slice(s,25-t,st.nodes2);
    if(res) st.successes++;
    std::lock_guard<std::mutex> g(SHM[sh]);
    SH[sh][cf].result=res?1:0;
  }
}

static void dfs(Ctx& cx,U pool,int k,U s,int cost){
  int t=P.t;
  if(k==t){ leaf(cx,s,cost); return; }
  int r=cx.r;
  while(pc(pool)>=t-k){
    int x=lo(pool); pool&=pool-1;
    int c=cost;
    for(U a=s;a;a&=a-1){ int d=HD[x][lo(a)]; if(d==1) c+=3; else if(d==2) c+=1; }
    if(c>P.cap) continue;
    U forb=NEARLT[r][x];
    for(int i=1;i<k;i++){ const U* row=COMP[x][cx.c[i]]; for(int j=0;j<i;j++) forb|=row[cx.c[j]]; }
    cx.c[k]=x;
    dfs(cx,pool&~forb,k+1,s|B(x),c);
  }
}

static std::vector<Task> TASKS;
static void gen(int r,int depth,int* c,U pool,int k,U s,int cost){
  int t=P.t;
  if(k==depth||k==t){ Task T; T.r=r; T.k=k; memcpy(T.c,c,sizeof(int)*16); T.pool=pool; T.smask=s; T.cost=cost; TASKS.push_back(T); return; }
  while(pc(pool)>=t-k){
    int x=lo(pool); pool&=pool-1;
    int cc=cost;
    for(U a=s;a;a&=a-1){ int d=HD[x][lo(a)]; if(d==1) cc+=3; else if(d==2) cc+=1; }
    if(cc>P.cap) continue;
    U forb=NEARLT[r][x];
    for(int i=1;i<k;i++) for(int j=0;j<i;j++) forb|=COMP[x][c[i]][c[j]];
    c[k]=x;
    gen(r,depth,c,pool&~forb,k+1,s|B(x),cc);
  }
}

int main(int argc,char** argv){
  if(argc<3){ fprintf(stderr,"usage: %s t cap [threads] [mode]\n",argv[0]); return 2; }
  P.t=atoi(argv[1]); P.cap=atoi(argv[2]);
  int nth= argc>3? atoi(argv[3]):8; P.mode= argc>4? atoi(argv[4]):0;
  init();
  // positive controls for the second-slice search: the note's 24-set of Q7 has slices of sizes 14 and 10
  {
    int w7[24]={0,1,6,10,21,23,24,36,43,45,51,58,61,62,71,79,80,91,92,102,105,108,112,115};
    U s0=0,s1=0; for(int i=0;i<24;i++){ if(w7[i]<64) s0|=B(w7[i]); else s1|=B(w7[i]-64); }
    U nd=0; int out[16];
    bool a=second_slice(s0,pc(s1),nd,out);
    bool b=second_slice(s0,pc(s1)+1,nd);
    fprintf(stderr,"[control] slice sizes %d,%d: completion to 24 found=%d, completion to 25 found=%d\n",pc(s0),pc(s1),(int)a,(int)b);
    if(!a||b) die("positive control failed");
  }
  int c[16];
  for(int r=1;r<=6;r++){
    memset(c,0,sizeof c);
    c[0]=0; c[1]=(1<<r)-1;
    U pool=~(NEARLT[r][0]|NEARLT[r][c[1]]);
    // all remaining vertices must be larger than c[1] for the increasing-order enumeration to be complete
    for(U a=pool;a;a&=a-1) if(lo(a)<c[1]) die("pool not above the fixed pair");
    int cost= r==1?3:(r==2?1:0);
    if(cost>P.cap) continue;
    gen(r,5,c,pool,2,B(0)|B(c[1]),cost);
  }
  fprintf(stderr,"[tasks] %zu\n",TASKS.size());
  std::atomic<size_t> next(0);
  std::vector<Ctx> ctx(nth);
  std::vector<std::thread> th;
  for(int i=0;i<nth;i++) th.emplace_back([&,i](){
    Ctx& cx=ctx[i];
    for(;;){
      size_t j=next.fetch_add(1); if(j>=TASKS.size()) break;
      Task& T=TASKS[j]; cx.r=T.r; memcpy(cx.c,T.c,sizeof(int)*16);
      dfs(cx,T.pool,T.k,T.smask,T.cost);
    }
  });
  for(auto& x:th) x.join();
  Stat tot;
  for(auto& cx:ctx){
    tot.emitted+=cx.st.emitted; tot.noteAccepted+=cx.st.noteAccepted; tot.myAccepted+=cx.st.myAccepted;
    tot.searches+=cx.st.searches; tot.successes+=cx.st.successes; tot.nodes2+=cx.st.nodes2;
    tot.stmt2viol+=cx.st.stmt2viol; tot.leafSidonFail+=cx.st.leafSidonFail;
    for(int r=0;r<7;r++) tot.emittedR[r]+=cx.st.emittedR[r];
    tot.minW=std::min(tot.minW,cx.st.minW); tot.maxW=std::max(tot.maxW,cx.st.maxW);
  }
  printf("t=%d cap=%d mode=%d emitted=%llu (r=1:%llu r=2:%llu r>=3:%llu) minW=%d maxW=%d stmt2_violations=%llu leaf_not_sidon=%llu\n",
         P.t,P.cap,P.mode,(unsigned long long)tot.emitted,(unsigned long long)tot.emittedR[1],(unsigned long long)tot.emittedR[2],
         (unsigned long long)(tot.emittedR[3]+tot.emittedR[4]+tot.emittedR[5]+tot.emittedR[6]),tot.minW,tot.maxW,
         (unsigned long long)tot.stmt2viol,(unsigned long long)tot.leafSidonFail);
  if(P.t>=13&&P.t<=15){
    printf("  note-filter accepted=%llu  referee-filter accepted=%llu  second-slice searches=%llu successes=%llu nodes=%llu\n",
           (unsigned long long)tot.noteAccepted,(unsigned long long)tot.myAccepted,(unsigned long long)tot.searches,
           (unsigned long long)tot.successes,(unsigned long long)tot.nodes2);
    if(P.mode==0){
      U orbits=0,orbR[7]={0,0,0,0,0,0,0},badcount=0,noNote=0,noMy=0,succ=0,unfinished=0,sumcount=0;
      for(int i=0;i<NSH;i++) for(auto& kv:SH[i]){
        const Orb& o=kv.second; orbits++; orbR[o.r]++; sumcount+=o.count;
        U expect=(U)o.onp*FACT[o.r]*FACT[6-o.r];
        if(expect%o.stab!=0 || expect/o.stab!=o.count) badcount++;
        if(!o.noteAcc) noNote++; if(!o.myAcc) noMy++;
        if(o.result==1) succ++; if(o.result==2) unfinished++;
      }
      printf("  orbits=%llu (r=1:%llu r=2:%llu) sum_of_orbit_counts=%llu orbit_stabiliser_mismatches=%llu\n",
             (unsigned long long)orbits,(unsigned long long)orbR[1],(unsigned long long)orbR[2],(unsigned long long)sumcount,(unsigned long long)badcount);
      printf("  orbits_without_note_accepted_rep=%llu orbits_without_referee_accepted_rep=%llu orbits_with_compatible_second_slice=%llu unfinished=%llu\n",
             (unsigned long long)noNote,(unsigned long long)noMy,(unsigned long long)succ,(unsigned long long)unfinished);
    }
  }
  return 0;
}
