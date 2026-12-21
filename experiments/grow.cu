// Extend labelled seeds by one or two points, omitting 2, 3 or 4 labels.
// nvcc -O3 -std=c++17 -arch=sm_89 grow.cu -o grow
// ./grow m k extra M < smaller.txt > larger.txt
// Input rows have m-extra entries in [-256,256]. Every new label is in [-M,M].
// This is a quadratic score filter. Equalities still require analytic lifting.
#define main scores_main
#include "scores.cu"
#undef main
#include <array>
constexpr int MAX_OUT=2000000;
constexpr int MAX_N=13;
constexpr int LIMIT=512;
constexpr int NUM=286; // 13 choose 3
struct Labels {int v[MAX_N];};
#ifdef __CUDACC__
__constant__ int deleted[715];
#else
int deleted[715];
#endif
struct Pair {int score;int bits;};
EACH void grow(int M,const Labels* src,int total,int n,int extra,int tests,U *out){
    int width=2*M+1, extent=(extra==2?width*width:width);
    for(U r=TID;r<U(total)*extent;r+=STRIDE){
        int p=r%width-M, q=(r/width)%width-M;
        if(extra==2 && p>=q)continue;
        int a[MAX_N], id=r/extent, base=n-extra;
        for(int i=0;i<base;i++)a[i]=src[id].v[i];
        if(!compatible(a,base,p))continue;
        a[base]=p;
        if(extra==2){
            if(!compatible(a,base+1,q))continue;
            a[base+1]=q;
        }
        // Record the supports of up to LIMIT pairs of triples.
        // If too many occur, keep the assignment for CPU review.
        int support[LIMIT], count=0;
        int head[256]={}, next[NUM];
        Pair t[NUM];
        int h=0;
        for(int i=2;i<n;i++)for(int j=1;j<i;j++)for(int k=0;k<j;k++){
            int score=Q(a[i],a[j],a[k]);
            int bits=(1<<i)|(1<<j)|(1<<k);
            int hash=(unsigned(score)*2654435761U)>>24;
            for(int v=head[hash];v && count<LIMIT;v=next[v-1])
                if(t[v-1].score==score)support[count++]=bits|t[v-1].bits;
            next[h]=head[hash];
            t[h]={score,bits};
            head[hash]=++h;
        }
        bool good=true;
        if(count<LIMIT){
            for(int i=0;i<tests;i++){
                bool ok=false;
                for(int j=0;j<count;j++){
                    if(!(support[j]&deleted[i])){ok=true;break;}
                }
                if(!ok){good=false;break;}
            }
        }
        if(good){
            U slot=atomicAdd(out,1ULL);
            if(slot<MAX_OUT)out[slot+1]=r;
            if(count==LIMIT)atomicAdd(out+MAX_OUT+1,1ULL);
        }
    }
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int n=std::atoi(argv[1]), k=std::atoi(argv[2]), extra=std::atoi(argv[3]), M=std::atoi(argv[4]);
    if(n>MAX_N||n<6||k<5||k>=n||n-k>4||(extra!=1&&extra!=2)||M<1||M>256)return 1;
    std::vector<Labels> src;
    Labels s={};
    while(std::scanf("%d",&s.v[0])==1){
        for(int i=1;i<n-extra;i++)if(std::scanf("%d",&s.v[i])!=1)return 2;
        for(int i=0;i<n-extra;i++)if(s.v[i]<-256||s.v[i]>256||
            !compatible(s.v,i,s.v[i]))return 3;
        src.push_back(s);
    }
    if(src.empty()||src.size()>1000000)return 4;
    int masks[715]={}, count=0;
    for(int i=0;i<(1<<n);i++)if(__builtin_popcount(i)==n-k)masks[count++]=i;
    std::vector<U> result(MAX_OUT+2);
    auto start=std::chrono::steady_clock::now();
#ifdef __CUDACC__
    U* out; Labels* input;
    CUDA(cudaMalloc(&input,src.size()*sizeof(Labels)));
    CUDA(cudaMalloc(&out,result.size()*sizeof(U)));
    CUDA(cudaMemset(out,0,result.size()*sizeof(U)));
    CUDA(cudaMemcpyToSymbol(deleted,masks,sizeof(masks)));
    CUDA(cudaMemcpy(input,src.data(),src.size()*sizeof(Labels),cudaMemcpyHostToDevice));
    grow<<<8192,128>>>(M,input,src.size(),n,extra,count,out);
    CUDA(cudaGetLastError());
    CUDA(cudaDeviceSynchronize());
    CUDA(cudaMemcpy(result.data(),out,result.size()*sizeof(U),cudaMemcpyDeviceToHost));
    CUDA(cudaFree(input)); CUDA(cudaFree(out));
#else
    std::copy(masks,masks+715,deleted);
    grow(M,src.data(),src.size(),n,extra,count,result.data());
#endif
    double secs=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::fprintf(stderr,"Rows %zu n %d k %d M %d extensions %llu overflow %llu time %.4f seconds\n",
                 src.size(),n,k,M,result[0],result[MAX_OUT+1],secs);
    if(result[0]>MAX_OUT)return 5;
    std::sort(result.begin()+1,result.begin()+1+result[0]);
    int w=2*M+1, extent=extra==2?w*w:w;
    for(U i=1;i<=result[0];i++){
        U r=result[i];
        Labels s=src[r/extent];
        for(int j=0;j<n-extra;j++)std::printf("%d ",s.v[j]);
        std::printf("%d",int(r%w)-M);
        if(extra==2)std::printf(" %d",int((r/w)%w)-M);
        std::printf("\n");
    }
}

