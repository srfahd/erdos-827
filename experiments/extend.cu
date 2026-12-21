// Extend seven-label integer seeds to nine by appending an ordered pair a<b.
// Check every seven-label restriction for at least one pair of equal scores.
// nvcc -O3 -std=c++17 -arch=sm_89 extend.cu -o extend
// ./extend M < seeds.txt > extensions.txt
// This is an integer candidate generator. Follow up with lift.py.
#define main scores_main
#include "scores.cu"
#undef main
#include <array>
#include <cstdint>
struct Seed {int v[7];};
constexpr U fullMask=(1ULL<<36)-1;
constexpr int MAX_OUT=2000000;
#ifdef __CUDACC__
__constant__ U coverage[512];
#else
U coverage[512];
#endif
struct Tuple {int score; int bits;};
EACH void extend(int M,const Seed *seeds,int size,U *out){
    int width=2*M+1;
    for(U r=TID;r<U(size)*width*width;r+=STRIDE){
        int p=r%width-M, q=(r/width)%width-M;
        if(p>=q)continue;
        int a[9]; int id=r/(width*width);
        for(int i=0;i<7;i++)a[i]=seeds[id].v[i];
        if(!compatible(a,7,p))continue;
        a[7]=p;
        if(!compatible(a,8,q))continue;
        a[8]=q;
        U seen=0;
        // A 128-bucket list stores full integer values, so hash collisions
        // change only the work and never count as a score tie.
        int head[128]={}, next[84];
        Tuple t[84];
        int h=0;
        for(int i=2;i<9;i++)for(int j=1;j<i;j++)for(int k=0;k<j;k++){
            int score=Q(a[i],a[j],a[k]);
            int bits=(1<<i)|(1<<j)|(1<<k);
            int hash=(unsigned(score)*2654435761U)>>25;
            for(int v=head[hash];v;v=next[v-1])
                if(t[v-1].score==score)seen|=coverage[bits|t[v-1].bits];
            next[h]=head[hash];
            t[h]={score,bits};
            head[hash]=++h;
        }
        if(seen==fullMask){
            U slot=atomicAdd(out,1ULL);
            if(slot<MAX_OUT)out[slot+1]=r;
        }
    }
}
int main(int argc,char**argv){
    int M=argc==2?std::atoi(argv[1]):0;
    if(M<1||M>256)return 1;
    std::vector<Seed> seeds;
    Seed s;
    while(std::scanf("%d",&s.v[0])==1){
        for(int i=1;i<7;i++) if(std::scanf("%d",&s.v[i])!=1)return 2;
        for(int i=0;i<7;i++) if(s.v[i]<-256||s.v[i]>256||
            !compatible(s.v,i,s.v[i]))return 3;
        seeds.push_back(s);
    }
    if(seeds.empty()||seeds.size()>1000000)return 4;
    U masks[512]={};
    for(int bits=0;bits<512;bits++){
        int id=0;
        for(int i=0;i<9;i++)for(int j=0;j<i;j++){
            if(!((bits>>i)&1)&&!((bits>>j)&1))masks[bits]|=1ULL<<id;
            id++;
        }
    }
    std::vector<U> result(MAX_OUT+1);
    auto start=std::chrono::steady_clock::now();
#ifdef __CUDACC__
    U* out; Seed* input;
    CUDA(cudaMalloc(&input,seeds.size()*sizeof(Seed)));
    CUDA(cudaMalloc(&out,result.size()*sizeof(U)));
    CUDA(cudaMemset(out,0,sizeof(U)));
    CUDA(cudaMemcpyToSymbol(coverage,masks,sizeof(masks)));
    CUDA(cudaMemcpy(input,seeds.data(),seeds.size()*sizeof(Seed),cudaMemcpyHostToDevice));
    extend<<<16384,128>>>(M,input,seeds.size(),out);
    CUDA(cudaGetLastError());
    CUDA(cudaDeviceSynchronize());
    CUDA(cudaMemcpy(result.data(),out,result.size()*sizeof(U),cudaMemcpyDeviceToHost));
    CUDA(cudaFree(input)); CUDA(cudaFree(out));
#else
    std::copy(masks,masks+512,coverage);
    extend(M,seeds.data(),seeds.size(),result.data());
#endif
    double secs=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::fprintf(stderr,"Seeds %zu M %d extensions %llu time %.4f seconds\n",
                 seeds.size(),M,result[0],secs);
    if(result[0]>MAX_OUT)return 5;
    std::sort(result.begin()+1,result.begin()+1+result[0]);
    int w=2*M+1;
    for(U i=1;i<=result[0];i++){
        U r=result[i];
        for(int x:seeds[r/(w*w)].v) std::printf("%d ",x);
        std::printf("%d %d\n",int(r%w)-M,int((r/w)%w)-M);
    }
}
