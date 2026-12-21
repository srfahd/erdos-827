// engine.c -- exact-by-fingerprint computation of circumradius coincidences.
// Input (stdin or file): "n p" then n lines "x y" (residues mod p, p < 2^62 prime).
// For every pivot x and unordered pair {a,b} computes R(x,a,b)^2 mod p and groups by value.
// Output: summary statistics (PE, E4u, E5u, Q, distinct radii, class-size histogram, per-pivot E).
// Equal rationals (or equal algebraic numbers under a ring hom to F_p) always give equal residues,
// so true coincidences are never missed; false coincidences have probability ~ 1/p per pair
// and are ruled out by re-running with a second independent prime (driver does this).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;
typedef uint64_t u64;
static u64 P;
static inline u64 mulm(u64 a, u64 b){ return (u64)(((u128)a*b)%P); }
static inline u64 addm(u64 a, u64 b){ u64 s=a+b; return s>=P? s-P: s; }
static inline u64 subm(u64 a, u64 b){ return a>=b? a-b: a+P-b; }
static u64 powm(u64 a, u64 e){ u64 r=1; while(e){ if(e&1) r=mulm(r,a); a=mulm(a,a); e>>=1;} return r; }
static inline u64 invm(u64 a){ return powm(a,P-2); }

typedef struct { u64 key; int a,b; } rec;
static int cmp_rec(const void*x,const void*y){ u64 a=((const rec*)x)->key,b=((const rec*)y)->key; return a<b?-1:(a>b); }
static int cmp_u64(const void*x,const void*y){ u64 a=*(const u64*)x,b=*(const u64*)y; return a<b?-1:(a>b); }
static int cmp_int(const void*x,const void*y){ int a=*(const int*)x,b=*(const int*)y; return a<b?-1:(a>b); }

int main(int argc,char**argv){
  FILE*f = argc>1? fopen(argv[1],"r"): stdin;
  const char* dumpfile = argc>2? argv[2]: NULL;   // optional: dump classes of size >= dumpmin
  int dumpmin = argc>3? atoi(argv[3]): 3;
  if(!f){fprintf(stderr,"cannot open\n");return 1;}
  int n; unsigned long long pp;
  if(fscanf(f,"%d %llu",&n,&pp)!=2){fprintf(stderr,"bad header\n");return 1;}
  P=pp;
  u64 *X=malloc(n*sizeof(u64)),*Y=malloc(n*sizeof(u64)),*N2=malloc(n*sizeof(u64));
  for(int i=0;i<n;i++){ unsigned long long a,b; if(fscanf(f,"%llu %llu",&a,&b)!=2){fprintf(stderr,"bad point\n");return 1;} X[i]=a%P; Y[i]=b%P; N2[i]=addm(mulm(X[i],X[i]),mulm(Y[i],Y[i])); }
  long npairs=(long)(n-1)*(n-2)/2;
  rec *R=malloc(npairs*sizeof(rec));
  u64 *den=malloc(npairs*sizeof(u64)),*pre=malloc((npairs+1)*sizeof(u64)),*num=malloc(npairs*sizeof(u64));
  u64 *cxn=malloc(npairs*sizeof(u64)),*cyn=malloc(npairs*sizeof(u64));
  long ntri=(long)n*(n-1)*(n-2)/6;
  u64 *G=malloc(ntri*sizeof(u64)); long gi=0;       // global radius keys, one per triangle
  u64 *CK=malloc(ntri*sizeof(u64)); long ci=0;      // circle keys for concyclicity check
  const u64 K1=0x1234567890abcdefULL%P, K2=0x0fedcba987654321ULL%P, K3=0x0123456789abcdefULL%P;
  long collinear=0;
  // histogram of class sizes over all (pivot, radius)
  long *hist=calloc(n+2,sizeof(long));
  double PE=0; long E4u=0; double pairsum=0; long maxm=0; double maxE=0; int argmaxE=-1;
  double *Ex=malloc(n*sizeof(double));
  long *E5x=malloc(n*sizeof(long));
  long distinct_pinned=0;
  int *ends=malloc(2*(size_t)n*sizeof(int)+16);
  FILE*df = dumpfile? fopen(dumpfile,"w"): NULL;
  for(int x=0;x<n;x++){
    long k=0;
    for(int a=0;a<n;a++){ if(a==x) continue;
      u64 dxa=subm(X[a],X[x]), dya=subm(Y[a],Y[x]);
      for(int b=a+1;b<n;b++){ if(b==x) continue;
        u64 dxb=subm(X[b],X[x]), dyb=subm(Y[b],Y[x]);
        u64 Dt=subm(mulm(dxa,dyb),mulm(dxb,dya));           // cross(a-x,b-x)
        // center numerators relative to x: c - x = ( |A|^2*By - |B|^2*Ay , |B|^2*Ax - |A|^2*Bx ) / (2 Dt), A=a-x,B=b-x
        u64 A2=addm(mulm(dxa,dxa),mulm(dya,dya)), B2=addm(mulm(dxb,dxb),mulm(dyb,dyb));
        u64 ux=subm(mulm(A2,dyb),mulm(B2,dya)), uy=subm(mulm(B2,dxa),mulm(A2,dxb));
        num[k]=addm(mulm(ux,ux),mulm(uy,uy));               // |c-x|^2 * 4 Dt^2
        den[k]=mulm(4%P,mulm(Dt,Dt));
        cxn[k]=ux; cyn[k]=uy;
        if(Dt==0){ collinear++; den[k]=1; num[k]=0; }
        R[k].a=a; R[k].b=b; k++;
      }
    }
    // batch inversion of den
    pre[0]=1; for(long i=0;i<k;i++) pre[i+1]=mulm(pre[i],den[i]);
    u64 inv=invm(pre[k]);
    for(long i=k-1;i>=0;i--){ u64 di=mulm(inv,pre[i]); inv=mulm(inv,den[i]); R[i].key=mulm(num[i],di);
      if(x<R[i].a){ // triangle counted once: x<a<b
        G[gi++]=R[i].key;
        // circle key: center = x + (ux,uy)/(2Dt); (2Dt)^{-1} = 2Dt * di  (since di = 1/(4Dt^2))
        // recover 2Dt: we did not store Dt; recompute cheaply
        int a=R[i].a,b=R[i].b;
        u64 dxa=subm(X[a],X[x]), dya=subm(Y[a],Y[x]), dxb=subm(X[b],X[x]), dyb=subm(Y[b],Y[x]);
        u64 Dt=subm(mulm(dxa,dyb),mulm(dxb,dya));
        u64 i2=mulm(mulm(2%P,Dt),di);
        u64 cx=addm(X[x],mulm(cxn[i],i2)), cy=addm(Y[x],mulm(cyn[i],i2));
        CK[ci++]=addm(addm(mulm(cx,K1),mulm(cy,K2)),mulm(R[i].key,K3));
      }
    }
    qsort(R,k,sizeof(rec),cmp_rec);
    double E=0; long e4=0; double ps=0;
    for(long i=0;i<k;){ long j=i; while(j<k && R[j].key==R[i].key) j++;
      long m=j-i; hist[m>n? n+1: m]++; E+=(double)m*m; ps+=(double)m*(m-1)/2; if(m>maxm) maxm=m; distinct_pinned++;
      if(m>=2){ long c=0; for(long q=i;q<j;q++){ ends[c++]=R[q].a; ends[c++]=R[q].b; }
        qsort(ends,c,sizeof(int),cmp_int);
        for(long q=0;q<c;){ long r=q; while(r<c && ends[r]==ends[q]) r++; long d=r-q; e4+=d*(d-1)/2; q=r; }
        if(df && m>=dumpmin){ fprintf(df,"%d %ld :",x,m); for(long q=i;q<j;q++) fprintf(df," (%d,%d)",R[q].a,R[q].b); fprintf(df,"\n"); }
      }
      i=j; }
    Ex[x]=E; PE+=E; E4u+=e4; pairsum+=ps; E5x[x]=(long)(ps)-e4;
    if(E>maxE){maxE=E; argmaxE=x;}
  }
  if(df) fclose(df);
  // global Q
  qsort(G,gi,sizeof(u64),cmp_u64);
  double Q=0; long h=0; long maxT=0; double conf=0;
  for(long i=0;i<gi;){ long j=i; while(j<gi && G[j]==G[i]) j++; long m=j-i; Q+=(double)m*m; conf+=(double)m*(m-1)/2; h++; if(m>maxT) maxT=m; i=j; }
  qsort(CK,ci,sizeof(u64),cmp_u64);
  long concyc=0; for(long i=1;i<ci;i++) if(CK[i]==CK[i-1]) concyc++;
  double E5u=pairsum-(double)E4u;
  printf("n %d\n",n);
  printf("collinear_triples_x3 %ld\n",collinear);
  printf("concyclic_flags %ld\n",concyc);
  printf("PE %.0f\n",PE);
  printf("pinned_pairsum %.0f\n",pairsum);
  printf("E4u %ld\n",E4u);
  printf("E5u %.0f\n",E5u);
  printf("Q %.0f\n",Q);
  printf("Qconf %.0f\n",conf);
  printf("distinct_radii %ld\n",h);
  printf("distinct_pinned_total %ld\n",distinct_pinned);
  printf("maxT %ld\n",maxT);
  printf("max_class %ld\n",maxm);
  printf("maxE %.0f at %d\n",maxE,argmaxE);
  printf("hist");
  for(int m=1;m<=n+1;m++) if(hist[m]) printf(" %d:%ld",m,hist[m]);
  printf("\n");
  printf("E5x");
  for(int x=0;x<n;x++) printf(" %ld",E5x[x]);
  printf("\n");
  return 0;
}
