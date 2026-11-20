// Count rational primes and completely split primes in Q(2^(1/37)).
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#ifdef _MSC_VER
#include <intrin.h>
#endif

using word = std::uint64_t;
constexpr unsigned bins = 1024;
constexpr word segment = 1 << 20;

static unsigned exponent(word x) {
#ifdef _MSC_VER
    unsigned long index;
    _BitScanReverse64(&index, x);
    return index;
#else
    return 63 - __builtin_clzll(x);
#endif
}

static unsigned bin_of(word x) {
    unsigned j = exponent(x);
    return j*bins + static_cast<unsigned>((x*bins >> j)-bins);
}

static word wide_product(word a, word b, word &high) {
#ifdef _MSC_VER
    return _umul128(a, b, &high);
#else
    __uint128_t product = static_cast<__uint128_t>(a)*b;
    high = static_cast<word>(product >> 64);
    return static_cast<word>(product);
#endif
}

static bool split37(word p) {
    word inv = 1;
    for (unsigned i=0; i<6; ++i) inv *= 2-p*inv;
    const word one = (std::numeric_limits<word>::max()%p+1)%p;
    word a = one, power = (p-1)/37;
    for (int i=exponent(power); i>=0; --i) {
        word high, carry_high;
        const word low = wide_product(a, a, high);
        wide_product(-inv*low, p, carry_high);
        a = high + carry_high + (low != 0);
        if (a>=p) a-=p;
        if ((power >> i)&1) {
            a+=a;
            if (a>=p) a-=p;
        }
    }
    return a==one;
}

struct SievePrime {word p, first;};

static std::vector<unsigned> base_primes(word limit) {
    std::vector<bool> live(limit+1,true);
    std::vector<unsigned> primes;
    for (word p=2; p<=limit; ++p) if (live[p]) {
        primes.push_back(static_cast<unsigned>(p));
        for (word m=p*p; m<=limit; m+=p) live[m]=false;
    }
    return primes;
}

static void count(word stride, word limit, std::vector<word> &counts,
                  std::vector<word> &splits) {
    word top = static_cast<word>(std::sqrt(static_cast<double>(limit)))+1;
    if (top*top < limit) throw std::runtime_error("small sieve base");
    std::vector<SievePrime> sieves;
    for (unsigned p : base_primes(top)) {
        if (stride%p==0) continue;
        word multiple=1;
        while ((multiple*p)%stride!=1) ++multiple;
        word residue=(multiple*p-1)/stride;
        word lower=(word(p)*p-1+stride-1)/stride;
        word first=residue;
        if (first<lower) first+=(lower-first+p-1)/p*p;
        sieves.push_back({p,first});
    }
    word end=(limit-1)/stride+1;
    std::vector<unsigned char> live(segment);
    for (word lo=1; lo<end; lo+=segment) {
        word len=std::min(segment,end-lo);
        std::fill(live.begin(),live.begin()+len,1);
        for (auto &s : sieves) {
            if (s.first>=lo+len) continue;
            word j=s.first-lo;
            for (;j<len;j+=s.p) live[j]=0;
            s.first=lo+j;
        }
        for (word j=0; j<len; ++j) if (live[j]) {
            word p=stride*(lo+j)+1;
            unsigned bin=bin_of(p);
            ++counts[bin];
            if (stride==74 && split37(p)) ++splits[bin];
        }
    }
}

int main(int argc,char **argv) {
    if (argc!=4) return 2;
    word ordinary=std::stoull(argv[1]), progression=std::stoull(argv[2]);
    if (ordinary<2 || ordinary>progression || progression>(word(1)<<42)) return 2;
    std::vector<word> all((exponent(progression)+1)*bins), ap(all), splits(all);
    ++all[bin_of(2)];
    count(2,ordinary,all,splits);
    count(74,progression,ap,splits);
    std::ofstream out(argv[3]);
    if (!out) return 3;
    for (unsigned i=0;i<all.size();++i)
        if (all[i] || ap[i]) out<<i<<" "<<all[i]<<" "<<ap[i]<<" "<<splits[i]<<"\n";
    if (!out) return 3;
    std::cerr<<"Counted prime bins through "<<ordinary<<" and "<<progression<<".\n";
}
