// anneal_pivot.c -- local search for large pinned energy at ONE pivot, in exact integer arithmetic.
// Inverted picture: pivot x = origin O; P* = N lattice points in [-M,M]^2 \ {0};
// for p,q in P*: 1/(2R(x,p',q'))^2 = dist(O, line pq)^2 = (p x q)^2 / |p-q|^2   (p' = inverse of p).
// General position of P u {x} is equivalent to:
//   (i) no two points collinear with O, (ii) no three collinear,
//   (iii) no three on a circle through O, (iv) no four concyclic.
// Objective: E = sum over values of (number of pairs with that value)^2.
// usage: anneal_pivot N M iters restarts seed
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
typedef long long ll;
static int N,M; static int px[128],py[128];
static uint64_t rs;
static inline uint64_t rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }
static ll gcdll(ll a,ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ ll t=a%b; a=b; b=t;} return a; }
static inline ll cross(ll ax,ll ay,ll bx,ll by){ return ax*by-ay*bx; }
// is point index i (with coordinates x,y) compatible with all others (excluding index i)?
static int valid_point(int i,int x,int y){
  if(x==0&&y==0) return 0;
  ll n2=(ll)x*x+(ll)y*y;
  for(int a=0;a<N;a++){ if(a==i) continue;
    if(px[a]==x&&py[a]==y) return 0;
    if(cross(x,y,px[a],py[a])==0) return 0;                       // (i)
  }
  for(int a=0;a<N;a++){ if(a==i) continue; ll na=(ll)px[a]*px[a]+(ll)py[a]*py[a];
    for(int b=a+1;b<N;b++){ if(b==i) continue; ll nb=(ll)px[b]*px[b]+(ll)py[b]*py[b];
      if(cross(px[a]-x,py[a]-y,px[b]-x,py[b]-y)==0) return 0;     // (ii)
      // (iii) O,p,a,b concyclic: det [[x,y,n2],[xa,ya,na],[xb,yb,nb]] = 0
      ll d3 = (ll)x*((ll)py[a]*nb-(ll)py[b]*na) - (ll)y*((ll)px[a]*nb-(ll)px[b]*na) + n2*cross(px[a],py[a],px[b],py[b]);
      if(d3==0) return 0;
      // (iv) p,a,b,c concyclic: translate by p
      ll ax=px[a]-x, ay=py[a]-y, bx=px[b]-x, by=py[b]-y; ll A=ax*ax+ay*ay, B=bx*bx+by*by;
      for(int c=b+1;c<N;c++){ if(c==i) continue; ll cx=px[c]-x, cy=py[c]-y; ll C=cx*cx+cy*cy;
        ll d4 = ax*(by*C-cy*B) - ay*(bx*C-cx*B) + A*(bx*cy-by*cx);
        if(d4==0) return 0; }
    }
  }
  return 1;
}
typedef struct { ll num,den; } frac;
static int cmpf(const void*u,const void*v){ const frac*a=u,*b=v; if(a->num!=b->num) return a->num<b->num?-1:1; if(a->den!=b->den) return a->den<b->den?-1:1; return 0; }
static frac keys[128*128];
static ll energy(int *maxclass){
  int k=0;
  for(int a=0;a<N;a++) for(int b=a+1;b<N;b++){
    ll c=cross(px[a],py[a],px[b],py[b]); ll num=c*c; ll dx=px[a]-px[b], dy=py[a]-py[b]; ll den=dx*dx+dy*dy;
    ll g=gcdll(num,den); keys[k].num=num/g; keys[k].den=den/g; k++; }
  qsort(keys,k,sizeof(frac),cmpf);
  ll E=0; int mc=0;
  for(int i=0;i<k;){ int j=i; while(j<k && cmpf(&keys[i],&keys[j])==0) j++; ll m=j-i; E+=m*m; if(m>mc) mc=m; i=j; }
  if(maxclass) *maxclass=mc;
  return E;
}
int main(int argc,char**argv){
  if(argc<6){ fprintf(stderr,"usage: N M iters restarts seed\n"); return 1; }
  N=atoi(argv[1]); M=atoi(argv[2]); ll iters=atoll(argv[3]); int restarts=atoi(argv[4]); rs=strtoull(argv[5],0,10)*2654435761ULL+88172645463325252ULL;
  ll bestE=0; int bx[128],by[128]; int bestmc=0;
  for(int r=0;r<restarts;r++){
    // random valid start
    for(int i=0;i<N;i++){ px[i]=1000000+i*7919; py[i]=1+i*i*104729+i; }  // far-away placeholders in general position-ish
    for(int i=0;i<N;i++){ int tries=0; for(;;){ int x=(int)(rnd()%(2*M+1))-M, y=(int)(rnd()%(2*M+1))-M;
        // temporarily treat only indices < i as present
        int saveN=N; N=i+1; int ok=valid_point(i,x,y); N=saveN; if(ok){ px[i]=x; py[i]=y; break; } if(++tries>200000){ fprintf(stderr,"cannot place point %d\n",i); return 2; } } }
    ll E=energy(NULL);
    double T0=4.0,T1=0.15;
    for(ll it=0;it<iters;it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      int i=rnd()%N; int x,y;
      if(rnd()%4==0){ x=px[i]+(int)(rnd()%5)-2; y=py[i]+(int)(rnd()%5)-2; if(x<-M||x>M||y<-M||y>M) continue; }
      else { x=(int)(rnd()%(2*M+1))-M; y=(int)(rnd()%(2*M+1))-M; }
      if(x==px[i]&&y==py[i]) continue;
      if(!valid_point(i,x,y)) continue;
      int ox=px[i],oy=py[i]; px[i]=x; py[i]=y;
      ll E2=energy(NULL);
      if(E2>=E || urand()<exp((double)(E2-E)/T)){ E=E2; if(E>bestE){ bestE=E; memcpy(bx,px,sizeof(int)*N); memcpy(by,py,sizeof(int)*N); } }
      else { px[i]=ox; py[i]=oy; }
    }
  }
  memcpy(px,bx,sizeof(int)*N); memcpy(py,by,sizeof(int)*N);
  ll E=energy(&bestmc);
  printf("N %d M %d bestE %lld trivial %d ratio_E_over_N2 %.4f maxclass %d\n",N,M,E,N*(N-1)/2,(double)E/((double)N*N),bestmc);
  printf("points");
  for(int i=0;i<N;i++) printf(" %d,%d",px[i],py[i]);
  printf("\n");
  return 0;
}
