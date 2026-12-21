// Enumerate signed integer seeds for the quadratic limit on a hyperbola.
// CUDA: nvcc -O3 -std=c++17 -arch=sm_89 scores.cu -o scores
// CPU: c++ -O3 -std=c++17 -x c++ scores.cu -o scores_cpu
// ./scores M  (1 <= M <= 64). Representatives have positive maximum modulus.
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <vector>
using U = unsigned long long;
constexpr int CAP = 65536;
#ifdef __CUDACC__
#include <cuda_runtime.h>
#define BOTH __host__ __device__
#define EACH_HELPER __device__
#define EACH __global__
#define TID (U(blockIdx.x)*blockDim.x+threadIdx.x)
#define STRIDE (U(gridDim.x)*blockDim.x)
#define CUDA(call) do { cudaError_t e=(call); if(e!=cudaSuccess){ \
    fprintf(stderr,"%s: %s\n",#call,cudaGetErrorString(e)); std::exit(2);} } while(0)
__constant__ U C[129][7];
#else
#define BOTH
#define EACH_HELPER
#define EACH
#define TID 0
#define STRIDE 1
U C[129][7];
inline U atomicAdd(U* p,U n){U a=*p;*p+=n;return a;}
inline int __ffsll(U v){return __builtin_ffsll(v);}
#endif
struct Ext {U ok, pos, neg;};
struct Result {U n, code[CAP];};

template<int K> EACH_HELPER void unrank(U r, int n, int *a){
    for(int k=K;k;k--){
        int lo=k-1, hi=n;
        while(hi-lo>1){
            int mid=(lo+hi)/2;
            if(C[mid][k]<=r) lo=mid; else hi=mid;
        }
        a[k-1]=lo;
        n=lo;
        r-=C[lo][k];
    }
}
BOTH int Q(int p,int x,int y){return p*p+x*x+y*y+p*x+p*y+x*y;}

BOTH bool compatible(const int *s,int size,int x){
    // No repeated labels and no zero sum using at most two of each label.
    // The existing labels already pass these tests.
    for(int i=0;i<size;i++){
        if(s[i]==x) return false;
        for(int j=i;j<size;j++){
            if(2*x+s[i]+s[j]==0) return false;
            for(int k=j;k<size;k++){
                if(i!=k && x+s[i]+s[j]+s[k]==0) return false;
            }
        }
    }
    return true;
}
BOTH bool tie(const int* a){
    // The two triples have one common pivot. Three matchings of the rest.
    for(int i=0;i<5;i++){
        int p=a[i], b=a[(i+1)%5], c=a[(i+2)%5], d=a[(i+3)%5], e=a[(i+4)%5];
        if(Q(p,b,c)==Q(p,d,e)||Q(p,b,d)==Q(p,c,e)||Q(p,b,e)==Q(p,c,d))
            return true;
    }
    return false;
}

EACH void extension_table(int M, Ext *tab){
    for(U r=TID;r<C[2*M][4];r+=STRIDE){
        int a[5]; unrank<4>(r,2*M,a);
        Ext mask={0,0,0};
        bool valid=true;
        for(int i=0;i<4;i++){
            a[i]-=M;
            if(!compatible(a,i,a[i])) valid=false;
        }
        if(valid){
            for(int j=1;j<=M;j++){
                U bit=1ULL<<(j-1);
                a[4]=j;
                if(compatible(a,4,j)){
                    mask.ok|=bit;
                    if(tie(a)) mask.pos|=bit;
                }
                // Old six-tuples may have only negative entries.
                a[4]=-j;
                if(compatible(a,4,-j) && tie(a)) mask.neg|=bit;
            }
        }
        tab[r]=mask;
    }
}
EACH void scan(int M, const Ext *tab,Result *out){
    for(U r=TID;r<C[2*M][6];r+=STRIDE){
        int a[6]; unrank<6>(r,2*M,a);
        int start=a[5]-M;
        if(start<M-a[0]) start=M-a[0];
        if(start>=M) continue;
        U ok=(~U(0))<<start;
        U cover[6]={};
        bool old=false;
        // For each four-set, its complementary pair in the old six is i,j.
        for(int i=0;i<5 && ok;i++){
            for(int j=i+1;j<6 && ok;j++){
                int k=0;
                U index=0;
                for(int l=0;l<6;l++) if(l!=i && l!=j)
                    index+=C[a[l]][++k];
                Ext f=tab[index];
                ok&=f.ok;
                cover[i]|=f.pos;
                cover[j]|=f.pos;
                // The old five-set omitting i can be represented in four
                // or five ways with nonzero fifth label. One is enough.
                for(int h=0;h<2;h++){
                    int z=a[h?i:j]-M;
                    if(z && (((z>0?f.pos:f.neg)>>((z>0?z:-z)-1))&1)){
                        cover[h?j:i]=~U(0);
                        old=true;
                    }
                }
            }
        }
        if(!old) continue;
        for(U m:cover) ok&=m;
        while(ok){
            int z=__ffsll(ok);
            U addr=atomicAdd(&out->n,1ULL);
            if(addr<CAP) out->code[addr]=64*r+z-1;
            ok&=ok-1;
        }
    }
}
int main(int argc,char**argv){
    int M=argc==2?std::atoi(argv[1]):0;
    if(M<1||M>64) return 1;
    U choose[129][7]={};
    for(int i=0;i<=128;i++){
        choose[i][0]=1;
        if(i)for(int j=1;j<=6;j++) choose[i][j]=choose[i-1][j-1]+choose[i-1][j];
    }
    U n4=choose[2*M][4], n6=choose[2*M][6];
    Result out={};
    auto start=std::chrono::steady_clock::now();
#ifdef __CUDACC__
    cudaDeviceProp dev; CUDA(cudaGetDeviceProperties(&dev,0));
    std::fprintf(stderr,"GPU %s\n", dev.name);
    CUDA(cudaMemcpyToSymbol(C,choose,sizeof(choose)));
    Ext* tab; Result* result;
    CUDA(cudaMalloc(&tab,(1+n4)*sizeof(Ext)));
    CUDA(cudaMalloc(&result,sizeof(Result)));
    CUDA(cudaMemset(result,0,sizeof(Result)));
    extension_table<<<4096,128>>>(M,tab);
    CUDA(cudaGetLastError());
    CUDA(cudaDeviceSynchronize());
    scan<<<16384,128>>>(M,tab,result);
    CUDA(cudaGetLastError());
    CUDA(cudaDeviceSynchronize());
    CUDA(cudaMemcpy(&out,result,sizeof(Result),cudaMemcpyDeviceToHost));
    CUDA(cudaFree(tab)); CUDA(cudaFree(result));
#else
    for(int i=0;i<=128;i++) for(int j=0;j<=6;j++) C[i][j]=choose[i][j];
    std::vector<Ext> tab(n4);
    extension_table(M,tab.data());
    scan(M,tab.data(),&out);
#endif
    double secs=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::fprintf(stderr,"M %d quartets %llu prefixes %llu seeds %llu seconds %.4f\n",M,n4,n6,out.n,secs);
    if(out.n>CAP) {std::fprintf(stderr,"Capacity exceeded. No partial data emitted.\n");return 3;}
    std::sort(out.code,out.code+out.n);
    for(U i=0;i<out.n;i++){
        U r=out.code[i]/64;
        int a[6],n=2*M;
        for(int k=6;k>0;k--){
            while(choose[n-1][k]>r)--n;
            a[k-1]=--n;
            r-=choose[n][k];
        }
        for(int v:a) std::printf("%d ",v-M);
        std::printf("%llu\n",out.code[i]%64+1);
    }
    return 0;
}
