// Integer certificates that an interval contains no possible eight-prime core fraction.
#pragma once
#include <cmath>
#include <cstdint>
#include <stdexcept>
#ifdef _MSC_VER
#include <__msvc_int128.hpp>
#endif

namespace farey {
using word=std::uint64_t;
#ifdef _MSC_VER
using wide=std::_Unsigned128;
#else
using wide=unsigned __int128;
#endif
constexpr word radix=word(1)<<63;
constexpr wide unit=wide(1)<<126;
constexpr word mask=radix-1;
struct Fraction { word numerator=0, denominator=0; };

inline double as_double(wide n) {
    return double(word(n>>64))*0x1p64+double(word(n));
}

inline double difference(wide a, wide b) {
    return a>=b ? as_double(a-b) : -as_double(b-a);
}

// H is the sum of 60 floored weights minus 2*unit. An actual target satisfies
// H <= unit*(t-1)^2/t < H+61. Floating point proposes a center; integers certify it.
inline bool exclude(wide H, word cap, wide threshold, Fraction* possible=nullptr) {
    word hh=word(H>>63), hl=word(H)&mask;
    double h=double(hh)*0x1p-63+double(hl)*0x1p-126;
    double root=(h+std::sqrt(h*(h+4.0)))*0.5;
    if (!(root>0x1p-45 && root<0.125)) return false;
    word r=word(root*0x1p63);
    auto rhs=[&](word k){return H+wide(hh)*k+((wide(hl)*k)>>63);};
    double correction=difference(wide(r)*r,rhs(r))/(2.0*double(r)-h*0x1p63);
    if (!(std::abs(correction)<0x1p16)) return false;
    r-=word(std::int64_t(std::round(correction)));
    double low=difference(rhs(r),wide(r)*r)/(double(r)*0x1p-62-h);
    if (!(std::abs(low)<0x1p63)) return false;
    std::int64_t signed_low=std::int64_t(low);
    if (signed_low<0) --r;
    if (!r || r>=radix/8) return false;
    word l=word(signed_low)&mask;
    wide center=(wide(r)<<63)+l;
    wide left=wide(r)*r+((wide(r)*l)>>62);
    wide right=rhs(r)+((wide(hh)*l)>>63);
    wide error=(left>=right ? left-right : right-left)+80;
    // The slope between this center and the true root exceeds r/radix.
    // Round radix/r up to a power of two so the resulting radius is outward.
    int shift=0;
    word normalized=r;
    while (normalized<radix) {normalized<<=1; ++shift;}
    if (error>(wide(1)<<60)>>shift) return false;
    word radius=word(error)<<shift;

    // Consecutive Euclidean remainders give a reduced fraction n/c with
    // residual |c*center - n*unit|. Stop as soon as this falls below unit/(2*cap).
    wide previous=unit, current=center;
    word last_c=0, c=1;
    while (current>=threshold) {
        wide rem=previous-current;
        word quotient=1;
        if (rem>=current) {
            quotient=word(previous/current);
            rem=previous-wide(quotient)*current;
        }
        word next_c=quotient*c+last_c;
        previous=current; current=rem;
        last_c=c; c=next_c;
    }
    wide uncertainty=wide(radius)*c;
    if (current+uncertainty>=2*threshold) return false;
    if (c>cap || current>uncertainty) return true;
    if (possible) {
        // The convergent numerator is the nearest integer to c*center/unit.
        wide scaled=wide(c)*r+((wide(c)*l)>>63);
        *possible={c+word((scaled+radix/2)>>63),c};
    }
    return false;
}

inline void check_known_fractions() {
    // Construct the mass interval from a known rational target by binary long division.
    for (word b:{100'003ULL, 123'456'791ULL, 32'495'778'113'759ULL,
                 23'755'962'903'580'799ULL, 201'211'707'653'279'983ULL})
        for (word a:{b/19, b/113, b/10007, word(1)}) {
            wide rem=wide(a)*a, den=wide(b)*(a+b), h=0;
            for (int i=0;i<126;++i) {
                rem*=2; h*=2;
                if (rem>=den) {rem-=den; ++h;}
            }
            for (word shift:{0,27,59}) if (h>shift) {
                Fraction recovered;
                if (exclude(h-shift,b,unit/(2*b),&recovered) ||
                    (recovered.denominator && wide(recovered.numerator)*b!=wide(recovered.denominator)*(a+b)))
                    throw std::runtime_error("lost a planted rational in the mass interval");
            }
        }
}
}
