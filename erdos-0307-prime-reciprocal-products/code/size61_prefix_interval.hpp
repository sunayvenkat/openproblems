// Locate the denominator of a short core after using the congruences at its known primes.
#pragma once
#include <numeric>
namespace prefix_interval {
using namespace core_interval;

struct Divisors {
    mpz_t baseline,base,candidate;
    Divisors() {mpz_inits(baseline,base,candidate,nullptr);}
    ~Divisors() {mpz_clears(baseline,base,candidate,nullptr);}
    bool contains(wide v,int q) {
        if (q && v%unsigned(q)==0) v/=unsigned(q);
        Limb limbs[2]{Limb(v),Limb(v>>64)};
        mpz_import(candidate,2,-1,sizeof(Limb),0,0,limbs);
        return mpz_divisible_p(base,candidate)!=0;
    }
};

inline Mass multiply(const Mass& a,Limb factor) {
    Mass result{};
    if (mpn_mul_1(result.data(),a.data(),4,factor)) throw std::overflow_error("Farey interval product");
    return result;
}

// A Farey fraction with denominator b is inside exactly when its residual is at most b*radius.
template<class Possible>
bool outward(wide d,wide b,Mass previous,Mass current,wide cap,Limb radius,Possible possible) {
    bool opposite=true;
    for (;;) {
        Mass limit=multiply(Mass{Limb(b),Limb(b>>64),0,0},radius);
        if (mpn_cmp(current.data(),limit.data(),4)>0) return false;
        if (possible(b)) return true;
        wide k=(cap+d)/b;
        if (k>(Limb(1)<<25)) return true;
        Mass scaled=multiply(current,Limb(k));
        Mass next=opposite ? add(scaled,previous) : sub(scaled,previous);
        opposite=false;
        wide next_b=k*b-d;
        d=b; b=next_b; previous=current; current=next;
    }
}

template<class Possible>
bool in_window(Mass z,wide cap,Limb radius,Possible possible,const Mass& scale=denominator,bool resolve_close=false) {
    if (mpn_cmp(z.data(),scale.data(),4)>=0) return true;
    Mass reflected=sub(scale,z);
    if (mpn_cmp(z.data(),reflected.data(),4)>0) z=reflected;
    Mass a=scale,b=z;
    wide previous=0,current=1;
    for (;;) {
        auto bracket=[&](wide last){
            wide other=previous+last*current;
            Mass remainder=sub(a,multiply(b,Limb(last)));
            return outward(other,current,remainder,b,cap,radius,possible)
                || outward(current,other,b,remainder,cap,radius,possible);
        };
        int shift=std::max(0,bits(a)-62);
        Limb lo=leading(b,shift);
        Limb k=lo ? leading(a,shift)/lo : 0;
        if (!lo || k>(Limb(1)<<24)) {
            // A very close convergent can exhaust the allowed denominator in one large step.
            if (!resolve_close) return true;
            wide last=(cap-previous)/current;
            if (last<=(Limb(1)<<24)) {
                Mass threshold=multiply(b,Limb(last)+1);
                if (mpn_cmp(a.data(),threshold.data(),4)>=0) return bracket(last);
            }
            return true;
        }
        Mass next=a;
        // Leading limbs propose a quotient. Check the Euclidean remainder in full precision.
        if (mpn_submul_1(next.data(),b.data(),4,k)) {next=add(next,b); --k;}
        if (mpn_cmp(next.data(),b.data(),4)>=0) {next=sub(next,b); ++k;}
        if (!k || mpn_cmp(next.data(),b.data(),4)>=0) return true;
        wide next_c=previous+k*current;
        if (next_c>cap) return bracket((cap-previous)/current);
        a=b; b=next; previous=current; current=next_c;
    }
}

template<class Possible>
bool possible_core(const Mass& total,Limits limits,int f,int shift,Possible possible,const Mass& known_q={},
                   bool resolve_close=false) {
    if (mpn_cmp(total.data(),denominator.data(),4)<=0 || limits.loss_bits>62) return true;
    Mass h=sub(total,denominator);
    if (mpn_cmp(h.data(),unit.data(),4)>=0) return true;
    Mass root=mass_root(h), upper=mass_root(add(h,Mass{limits.loss,0,0,0}));
    Mass delta=sub(upper,root);
    if (bits(delta)>62) return true;
    root=add(root,Mass{delta[0]/2,0,0,0});
    // total misses fewer than 60 units. Center both the total and the square-root interval.
    Mass known=unit;
    if (f!=2) {
        Mass extra{};
        mpn_divrem_1(extra.data(),0,denominator.data(),4,f/2);
        known=add(known,extra);
    }
    known=add(known,add(known_q,known_q));
    Mass center=add(sub(total,known),Mass{30,0,0,0});
    center[3]+=Limb(shift)*denominator[3];
    if (mpn_cmp(center.data(),root.data(),4)<0) return true;
    Limb square=Limb(f)*f, radius=(delta[0]/2+36)/square+2;
    wide cap=(wide(1)<<limits.cap_bits)/unsigned(f);
    for (auto z:{sub(center,root),add(center,root)}) {
        mpn_divrem_1(z.data(),0,z.data(),4,square);
        if (in_window(z,cap,radius,possible,denominator,resolve_close)) return true;
    }
    return false;
}

inline void check_controls(Limits limits,int f,const std::vector<int>& primes,int low,bool same) {
    for (int cap:{12,37,71}) for (int z:{170131,419500,813407}) for (int radius:{31,2800,19000}) {
        int scale=1'000'003;
        std::vector<bool> found(cap+1),expected(cap+1);
        for (int b=1;b<=cap;++b) for (int n=0;n<=b;++n)
            if (std::gcd(n,b)==1 && std::abs(b*z-n*scale)<=b*radius) expected[b]=true;
        bool fallback=in_window(Mass{Limb(z),0,0,0},wide(cap),radius,
            [&](wide b){found[size_t(b)]=true; return false;},Mass{Limb(scale),0,0,0});
        if (fallback || found!=expected) throw std::runtime_error("Farey interval disagrees with direct enumeration");
    }
    mpz_t u,v,t,d,n,num,den,temp;
    mpz_inits(u,v,t,d,n,num,den,temp,nullptr);
    mpz_set_ui(u,low);
    for (int i=0;i<59;++i) mpz_mul_ui(u,u,primes[i]);
    // Plant one rational on each side of 1 and use the exact mass identity.
    wide test_den=(wide(1)<<std::min(85,limits.cap_bits-5))-1;
    while (test_den%3==0 || test_den%5==0) test_den-=2;
    Limb limbs[]{Limb(test_den),Limb(test_den>>64)};
    mpz_import(v,2,-1,sizeof(Limb),0,0,limbs);
    for (int side:{-1,1}) for (int shift:{3,f*f-1}) {
        mpz_mul_ui(t,v,500-(f==2 ? 0 : 2000/f)+side*39);
        mpz_fdiv_q_ui(t,t,1000);
        mpz_mul(temp,v,v); mpz_mul_ui(temp,temp,2); mpz_sqrt(temp,temp);
        mpz_fdiv_q_ui(temp,temp,101); mpz_add(t,t,temp);
        for (;;) {
            mpz_add_ui(t,t,1);
            mpz_mul_ui(temp,v,shift); mpz_add(temp,temp,t);
            if (mpz_fdiv_ui(temp,f*f)) continue;
            mpz_gcd(temp,t,v);
            if (mpz_cmp_ui(temp,1)==0) break;
        }
        mpz_mul_ui(d,v,f);
        mpz_mul_ui(n,v,f==2 ? 1 : f/2+2); mpz_addmul_ui(n,t,f);
        if (same) {mpz_mul_ui(n,n,low); mpz_add(n,n,d); mpz_mul_ui(d,d,low);}
        mpz_mul(num,n,n); mpz_addmul(num,d,d); mpz_mul(num,num,u);
        mpz_pow_ui(temp,d,4); mpz_sub(num,num,temp);
        mpz_mul(den,n,d); mpz_mul(den,den,u); mpz_mul_2exp(num,num,224);
        mpz_fdiv_q(num,num,den);
        Mass total{};
        mpz_export(total.data(),nullptr,-1,sizeof(Limb),0,0,num);
        for (Limb rounding:{Limb(0),Limb(59)}) {
            bool visited=false;
            if (!possible_core(sub(total,Mass{rounding,0,0,0}),limits,f,shift,
                [&](wide b){return visited=(b==test_den);},same ? weight(low) : Mass{},low>1'000'000))
                throw std::runtime_error("excluded a planted prefix denominator");
            if (!visited) throw std::runtime_error("planted prefix fallback at side "+std::to_string(side)
                +", shift "+std::to_string(shift)+", rounding "+std::to_string(rounding));
        }
    }
    mpz_clears(u,v,t,d,n,num,den,temp,nullptr);
}
}
