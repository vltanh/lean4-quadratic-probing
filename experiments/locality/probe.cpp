// C++17. Reference probe generator and repeatable probe-count experiment.
// A key supplies seven stable random words. As no key moves, lookup can
// regenerate its order and stop at a match or the first nonfull group.
// This experiment stores group sizes only. It measures no wall-clock times.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <random>
#include <vector>
using Word=std::uint64_t;
using Seed=std::array<Word,7>;
enum class Method {linear,triangular,window,hybrid,annuli,jitter};
struct Cost {Word probes=0, radius=0;};

template<class Hit>
Cost search(Word n, const Seed& seed, Method method, Hit hit) {
    assert(n>0 && !(n&(n-1)) && n<=(1ULL<<31));
    const Word h=seed[0] & (n-1);
    Cost c;
    auto probe=[&](Word offset) {
        ++c.probes;
        const Word d=offset&(n-1);
        c.radius=std::max(c.radius,std::min(d,n-d));
        return hit((h+d)&(n-1));
    };
    if(method==Method::linear || method==Method::triangular) {
        Word offset=0;
        for(Word i=0;i<n;++i) {
            if(probe(offset)) return c;
            offset+=(method==Method::linear ? 1 : i+1);
        }
        return c;
    }
    // The optional 16-probe triangular prefix has fixed length.
    const Word L=(method==Method::window ? 1 : 16);
    for(Word i=0;i<std::min(n,L);++i)
        if(probe(i*(i+1)/2)) return c;
    if(n<=L) return c;
    int phase=0;
    for(Word k=std::max(Word(2),L);k<=n;k*=2,++phase) {
        if(method==Method::jitter) {
            if(k==n) {
                for(Word i=0;i<n;++i)
                    if(probe(i)) return c;
                break;
            }
            const int s=phase%3;
            const Word a=seed[1+2*s], b=seed[2+2*s];
            Word r=b;
            for(Word i=k;i<2*k;++i,r+=a) {
                Word u=(r/k)&(2*k-1);
                Word offset=i*(i+1)/2+u*(i+1)/(2*k);
                if(probe(offset)) return c;
            }
            continue;
        }
        if(method==Method::annuli) {
            const Word W=std::min(n,k*k/2);
            const int s=phase%3;
            const Word a=seed[1+2*s], b=seed[2+2*s];
            Word r=b;
            for(Word i=0;i<k;++i,r+=a)
                if(probe(W+i+(r&(W-k)))) return c;
            continue;
        }
        const Word W=std::min(n,k*k);
        for(int s=0;s<3;++s) {
            const Word a=seed[1+2*s], b=seed[2+2*s];
            Word r=b;
            for(Word i=0;i<k;++i,r+=a) {
                const Word offset=i+(r&(W-k)); // retain bits from log2(k) through log2(W)-1
                if(probe(offset)) return c;
            }
        }
        if(k==n) break; // first round of the last phase already covers all groups
    }
    return c; // for queries on fully occupied tables only
}
Seed draw(std::mt19937_64& rng) {
    Seed s;
    for(auto& v:s) v=rng();
    return s;
}
struct Stats {
    Word count=0,probes=0,radius=0;
    std::vector<Word> lengths;
    void add(Cost c) {++count; probes+=c.probes; radius+=c.radius; lengths.push_back(c.probes);}
};
int main() {
    const Word n=1<<15, repeats=32, queries=4096;
    const std::array<Word,5> inv={2,8,32,128,512};
    const char* names[]={"linear","triangular","window","hybrid16","annuli16","jitter16"};
    std::cout<<"groups,capacity,inverse_slack,method,tables,queries_per_table,mean_probes,p99_probes,mean_radius\n";
    for(int b: {1,8}) for(int m=0;m<6;++m) {
        std::array<Stats,5> stats{};
        for(Word trial=0;trial<repeats;++trial) {
            std::mt19937_64 rng(918273645ULL+trial);
            std::vector<int> size(n);
            Word used=0;
            for(std::size_t j=0;j<inv.size();++j) {
                Word target=n*b-n*b/inv[j];
                while(used<target) {
                    bool placed=false;
                    search(n,draw(rng),Method(m),[&](Word x){
                        if(size[x]==b) return false;
                        ++size[x]; placed=true; return true;
                    });
                    assert(placed);
                    ++used;
                }
                for(Word q=0;q<queries;++q) {
                    bool found=false;
                    auto c=search(n,draw(rng),Method(m),[&](Word x){return found=(size[x]<b);});
                    assert(found);
                    stats[j].add(c);
                }
            }
        }
        for(std::size_t j=0;j<inv.size();++j) {
            auto& a=stats[j];
            std::sort(a.lengths.begin(),a.lengths.end());
            std::cout<<n<<','<<b<<','<<inv[j]<<','<<names[m]<<','<<repeats<<','<<queries<<','
                     <<std::fixed<<std::setprecision(4)<<double(a.probes)/a.count<<','
                     <<a.lengths[(99*a.count+99)/100-1]<<','<<double(a.radius)/a.count<<'\n';
        }
    }
}
