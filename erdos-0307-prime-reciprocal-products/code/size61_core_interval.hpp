// Exact exclusion for a bounded core product, with W = 2^224.
#pragma once
#include <gmp.h>

namespace core_interval {
using Limb = mp_limb_t;
using Mass = std::array<Limb,4>;
using farey::wide;
static_assert(GMP_NUMB_BITS==64, "the interval certificate uses 64-bit GMP limbs");
constexpr Mass unit{0,0,0,Limb(1)<<32};
constexpr Mass denominator{0,0,0,Limb(1)<<33};

struct Limits { int cap_bits, loss_bits; Limb loss; };
inline Limits limits(int cap_bits,int low,const std::vector<int>& primes,int same_high=0) {
    mpz_t n,d;
    mpz_init_set_ui(n,10);
    mpz_mul_2exp(n,n,224+2*cap_bits);
    if (same_high) mpz_mul_ui(n,n,same_high);
    mpz_init_set_ui(d,same_high ? 9 : 9*low);
    for (int i=0;i<59;++i) mpz_mul_ui(d,d,primes[i]);
    mpz_cdiv_q(n,n,d);
    mpz_add_ui(n,n,60);
    int loss_bits=int(mpz_sizeinbase(n,2));
    Limb loss=mpz_getlimbn(n,0);
    mpz_clears(n,d,nullptr);
    return {cap_bits,loss_bits,loss};
}

inline Mass add(const Mass& a,const Mass& b) {
    Mass r;
    mpn_add_n(r.data(),a.data(),b.data(),4);
    return r;
}
inline Mass sub(const Mass& a,const Mass& b) {
    Mass r;
    mpn_sub_n(r.data(),a.data(),b.data(),4);
    return r;
}
inline Mass weight(int p) {
    Mass r;
    mpn_divrem_1(r.data(),0,unit.data(),4,Limb(p));
    return r;
}
inline int bits(const Mass& a) {
    for (int j=3;j>=0;--j) if (a[j]) return 64*j+int(mpn_sizeinbase(&a[j],1,2));
    return 0;
}
inline Limb leading(const Mass& a,int shift) {
    int j=shift/64, k=shift%64;
    return (a[j]>>k) | (k && j<3 ? a[j+1]<<(64-k) : 0);
}
// The distance from c*z to the nearest multiple of 2W.
inline Mass remainder(wide c,const Mass& z) {
    Mass r;
    mpn_mul_1(r.data(),z.data(),4,Limb(c));
    if (Limb hi=Limb(c>>64)) mpn_addmul_1(r.data()+1,z.data(),3,hi);
    r[3]&=denominator[3]-1;
    return r[3]>=unit[3] ? sub(denominator,r) : r;
}

inline bool exclude_fraction(const Mass& z,int threshold,int error_bits) {
    Mass u=denominator, v=z;
    wide previous=0,c=1;
    for (int block=0;block<8;++block) {
        int length=bits(v);
        if (length<=threshold) {
            // The residual is below W/cap. If it exceeds c*error, the interval is empty.
            Mass coefficient{Limb(c),Limb(c>>64),0,0};
            return length>bits(coefficient)+error_bits;
        }
        int shift=bits(u)-62;
        Limb a=leading(u,shift), b=leading(v,shift);
        Limb stop=Limb(1)<<42;
        if (shift<=threshold) stop=std::max(stop,Limb(1)<<(threshold-shift));
        if (b<stop || b>a) return false;
        // Leading bits only propose denominators. Recompute each residual exactly.
        while (b>=stop) {
            Limb q=a/b, rem=a%b;
            if (c>(wide(1)<<96)) return false;
            wide next=previous+q*c;
            a=b; b=rem; previous=c; c=next;
        }
        u=remainder(previous,z);
        v=remainder(c,z);
        if (bits(v)>=length || mpn_cmp(v.data(),u.data(),4)>0) return false;
    }
    return false;
}

inline Mass mass_root(const Mass& h) {
    Mass plus=h;
    plus[3]+=4*unit[3];
    std::array<Limb,8> square;
    mpn_mul_n(square.data(),h.data(),plus.data(),4);
    int n=8;
    while (!square[n-1]) --n;
    Mass root{};
    mpn_sqrtrem(root.data(),nullptr,square.data(),n);
    return root;
}

inline bool exclude(const Mass& h,Limits limits) {
    if (!bits(h) || mpn_cmp(h.data(),unit.data(),4)>=0) return false;
    Mass root=mass_root(h);
    // For any possible v=t-1, z <= 2W*v < z+2^error_bits.
    int error_bits=limits.loss_bits+3+std::max(0,225-bits(root));
    return exclude_fraction(add(h,root),224-limits.cap_bits,error_bits);
}

inline void check_known_fractions(Limits limits) {
    mpz_t a,b,h,t;
    mpz_inits(a,b,h,t,nullptr);
    for (const char* decimal:{"123456791","23755962903580799","302231454903657293676593",
                              "309485009821345068724780969","19807040628566084398385987521"}) {
        mpz_set_str(b,decimal,10);
        if (int(mpz_sizeinbase(b,2))>limits.cap_bits) continue;
        for (int divisor:{7,113,10007}) {
            mpz_fdiv_q_ui(a,b,divisor);
            mpz_add(t,a,b);
            mpz_mul(t,t,b);
            mpz_mul(h,a,a);
            mpz_mul_2exp(h,h,224);
            mpz_fdiv_q(h,h,t);
            Mass value{};
            mpz_export(value.data(),nullptr,-1,sizeof(Limb),0,0,h);
            for (Limb loss:{Limb(0),Limb(59),(Limb(1)<<limits.loss_bits)-1})
                if (exclude(sub(value,Mass{loss,0,0,0}),limits))
                    throw std::runtime_error("lost a planted core fraction");
        }
    }
    mpz_clears(a,b,h,t,nullptr);
}
}
