// Enumerate the 59 smaller primes and test the possible short sides at total size 61.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <mutex>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
#include "size61_nine_farey.hpp"
#ifdef ERDOS307_GMP
#include "size61_core_interval.hpp"
#include "size61_prefix_interval.hpp"
#endif

using i64 = std::int64_t;
using u64 = std::uint64_t;
using Id = std::uint8_t;
using Four = std::array<Id, 4>;
constexpr int baseline = 59;
constexpr i64 scale = i64(1) << 48;
constexpr int mass_scale = 1 << 26;

struct Choice {
    std::array<u64, 4> bits{};
    std::array<Id, 10> ids{};
    i64 cost = 0;
    int compatible = 0;
    bool has(int i) const { return (bits[i/64] >> (i%64)) & 1; }
};
struct Group { int h; std::vector<Choice> omit, insert; };
struct Triple { Id i, j, k, high; int weight, low_weight; };
struct Entry { int residue, triple, next; };
struct Counts { i64 prefixes=0, tested=0, splits=0, fifth=0, sixth=0, integral=0; };

int lower_tail = 311;
std::vector<int> primes, weights, base_residues;
std::vector<std::vector<int>> inverse_square;
std::vector<Group> groups;
std::vector<Triple> triples;
std::array<int, 9> omit_weight{};
i64 base_weight = 0;
int base_mass = 0;
std::mutex output_mutex;

int residue(i64 v, int m) {
    int r = int(v % m);
    return r < 0 ? r+m : r;
}
int inverse(int p, int m) {
    i64 a=p, b=m, x=1, y=0;
    while (b) {
        i64 q=a/b, r=a%b, z=x-q*y;
        a=b; b=r; x=y; y=z;
    }
    if (a!=1) throw std::runtime_error("nonunit inverse");
    return residue(x,m);
}
// Floor every replacement cost and round each term of the available budget up.
i64 budget(int largest) {
    int z=std::max(lower_tail,largest);
    return base_weight - 2*scale + (scale+z-1)/z + 1;
}

void choices(Group& group, bool insert, const std::vector<Id>& ids, const std::vector<i64>& sums,
             int start, int used, i64 cost, i64 other_minimum, Choice& current) {
    int left=group.h-used;
    if (left==0) {
        current.cost=cost;
        if (!insert) { group.omit.push_back(current); return; }
        int largest=used ? primes[current.ids[used-1]] : primes[baseline-1];
        i64 lim=budget(largest)-cost;
        auto it=std::upper_bound(group.omit.begin(),group.omit.end(),lim,
                                 [](i64 x, const Choice& o){ return x<o.cost; });
        current.compatible=int(it-group.omit.begin());
        if (current.compatible) group.insert.push_back(current);
        return;
    }
    for (int i=start; i+left<=int(ids.size()); ++i) {
        i64 least=cost+sums[i+left]-sums[i]+other_minimum;
        if (least>budget(insert ? primes[ids[i+left-1]] : lower_tail)) break;
        int p=ids[i];
        current.ids[used]=Id(p);
        current.bits[p/64] ^= u64(1)<<(p%64);
        choices(group,insert,ids,sums,i+1,used+1,cost+sums[i+1]-sums[i],other_minimum,current);
        current.bits[p/64] ^= u64(1)<<(p%64);
    }
}

void prepare() {
    for (int p=2;p<=1587;++p) {
        bool prime=true;
        for (int q=2;q*q<=p;++q) if (p%q==0) { prime=false; break; }
        if (prime) primes.push_back(p);
    }
    if (primes.size()>255 || primes[baseline-1]!=277) throw std::runtime_error("prime pool");
    std::vector<Id> low, high;
    std::vector<i64> lo_sum{0}, hi_sum{0};
    for (int i=baseline-1;i>=0;--i) {
        int p=primes[i];
        low.push_back(Id(i));
        lo_sum.push_back(lo_sum.back()+scale*(277-p)/(277*p));
        base_weight+=(scale+p-1)/p;
        base_mass+=(mass_scale+p-1)/p;
    }
    for (int i=baseline;i<int(primes.size());++i) {
        int p=primes[i];
        high.push_back(Id(i));
        hi_sum.push_back(hi_sum.back()+scale*(p-277)/(277*p));
    }
    for (int h=0;lo_sum.at(h)+hi_sum.at(h)<=budget(lower_tail);++h) {
        if (h>10) throw std::runtime_error("replacement array too short");
        groups.push_back({h,{},{}});
        auto& group=groups.back();
        Choice current;
        choices(group,false,low,lo_sum,0,0,0,hi_sum[h],current);
        std::sort(group.omit.begin(),group.omit.end(),[](const Choice& a,const Choice& b){return a.cost<b.cost;});
        choices(group,true,high,hi_sum,0,0,0,lo_sum[h],current);
    }
    for (int p:primes) weights.push_back(mass_scale/p);
    for (int h=1;h<=8;++h) omit_weight[h]=omit_weight[h-1]+weights[baseline-h];
    for (int p:primes) {
        std::vector<int> row;
        i64 sum=0;
        for (int j=0;j<int(primes.size());++j) {
            int inv=primes[j]==p ? 0 : inverse(primes[j],p*p);
            row.push_back(inv);
            if (j<baseline) sum+=inv;
        }
        base_residues.push_back(residue(sum,p*p));
        inverse_square.push_back(std::move(row));
    }
    for (int i=3;i<int(primes.size());++i)
      for (int j=i+1;j<int(primes.size());++j)
        for (int k=j+1;k<int(primes.size());++k) {
            int h=0, small=0, total=0;
            i64 loss=0;
            for (int n:{i,j,k}) {
                total+=weights[n];
                if (n<baseline) small+=weights[n];
                else { ++h; loss+=scale*(primes[n]-277)/(277*primes[n]); }
            }
            if (loss+lo_sum[h]<=budget(primes[k]))
                triples.push_back({Id(i),Id(j),Id(k),Id(h),total,small});
        }
}

int set_residue(const Choice& s, int h, const std::vector<int>& inv, int mod) {
    i64 sum=0;
    for (int j=0;j<h;++j) sum+=inv[s.ids[j]];
    return int(sum%mod);
}

bool row_matches(int p, int target, const Four& prefix, const Triple& g, const Choice& o, const Choice& in, int h) {
    const auto& inv=inverse_square[p];
    i64 value=base_residues[p]-target-inv[g.i]-inv[g.j]-inv[g.k];
    for (Id r:prefix) value-=inv[r];
    for (int j=0;j<h;++j) value+=inv[in.ids[j]]-inv[o.ids[j]];
    return value % (primes[p]*primes[p])==0;
}

void report(const Four& c, const Triple& g, const Choice& o, const Choice& in) {
    std::lock_guard<std::mutex> lock(output_mutex);
    std::cout<<"SPLIT";
    for (Id p:c) std::cout<<' '<<primes[p];
    for (Id p:{g.i,g.j,g.k}) std::cout<<' '<<primes[p];
    std::cout<<" |";
    for (int j=0;j<int(primes.size());++j) {
        if (std::find(c.begin(),c.end(),j)!=c.end() || j==g.i || j==g.j || j==g.k) continue;
        if (j<baseline ? !o.has(j) : in.has(j)) std::cout<<' '<<primes[j];
    }
    std::cout<<std::endl;
}

bool search(const Four& c, const std::vector<Group>& domain, Counts& counts,
            const std::vector<Id>& planted_partner={}) {
    int product=1, weight=0, low_weight=0, n_high=0;
    u64 fixed_low=0;
    for (int n:c) {
        product*=primes[n]; weight+=weights[n];
        if (n<baseline) { fixed_low|=u64(1)<<n; low_weight+=weights[n]; }
        else ++n_high;
    }
    i64 square=i64(product)*product;
    if (square>2'000'000'000) throw std::runtime_error("prefix modulus out of range");
    if (n_high>1) throw std::runtime_error("unexpected prefix above 277");
    int mod=int(square), derivative=0;
    for (Id n:c) derivative+=product/primes[n];
    std::vector<int> inv(primes.size());
    for (int i=0;i<int(primes.size());++i)
        if (product%primes[i]) inv[i]=inverse(primes[i],mod);
    i64 target=i64(product)*inverse(derivative,mod);
    std::vector<int> row_targets=primes;
    if (!planted_partner.empty()) {
        target=0;
        for (Id q:planted_partner) target+=inv[q];
        for (int i=0;i<int(primes.size());++i) {
            i64 sum=0;
            for (Id q:planted_partner) sum+=inverse_square[i][q];
            row_targets[i]=residue(sum,primes[i]*primes[i]);
        }
    }
    i64 base=-target;
    for (int i=0;i<baseline;++i) base+=inv[i];
    int offset=residue(base,mod);
    std::vector<Entry> entries;
    for (int j=0;j<int(triples.size());++j) {
        const auto& g=triples[j];
        if (g.i<=c[3]) continue;
        int w=weight+g.weight;
        int tail=std::max(lower_tail,primes[g.k]);
        int upper=w+8+(mass_scale+tail-1)/tail;
        if (i64(w)*100>i64(mass_scale)*108 || i64(upper)*1000<i64(mass_scale)*926) continue;
        int partner=base_mass-low_weight-g.low_weight-omit_weight[n_high+g.high];
        if (i64(upper)*partner<i64(mass_scale)*mass_scale) continue;
        int key=int((i64(inv[g.i])+inv[g.j]+inv[g.k])%mod);
        entries.push_back({key,j,-1});
    }
    if (entries.empty()) return false;
    ++counts.prefixes;
    unsigned length=1;
    while (length<4*entries.size() && length<unsigned(mod)) length*=2;
    std::vector<int> heads(length,-1);
    auto bucket=[length](unsigned r){return (r^(r>>16)) & (length-1);};
    for (int j=0;j<int(entries.size());++j) {
        unsigned k=bucket(entries[j].residue);
        entries[j].next=heads[k]; heads[k]=j;
    }
    bool recovered=false;
    for (const Group& group:domain) {
        std::vector<int> omissions;
        for (const auto& o:group.omit)
            omissions.push_back((o.bits[0]&fixed_low) ? -1 : set_residue(o,group.h,inv,mod));
        for (const auto& in:group.insert) {
            if (n_high && !in.has(c[3])) continue;
            int gain=residue(i64(offset)+set_residue(in,group.h,inv,mod),mod);
            for (int j=0;j<in.compatible;++j) {
                int loss=omissions[j];
                if (loss<0) continue;
                ++counts.tested;
                int key=gain-loss;
                if (key<0) key+=mod;
                const Choice& o=group.omit[j];
                auto member=[&](int n){return n<baseline ? !o.has(n) : in.has(n);};
                for (int e=heads[bucket(key)];e>=0;e=entries[e].next) {
                    if (entries[e].residue!=key) continue;
                    const auto& g=triples[entries[e].triple];
                    if (!member(g.k) || !member(g.j) || !member(g.i)) continue;
                    ++counts.splits;
                    if (!row_matches(g.k,row_targets[g.k],c,g,o,in,group.h)) continue;
                    ++counts.fifth;
                    if (!row_matches(g.j,row_targets[g.j],c,g,o,in,group.h)) continue;
                    ++counts.sixth;
                    if (!row_matches(g.i,row_targets[g.i],c,g,o,in,group.h)) continue;
                    ++counts.integral;
                    if (planted_partner.empty()) report(c,g,o,in);
                    else if (std::none_of(planted_partner.begin(),planted_partner.end(),[&](Id n){
                        return n==g.i || n==g.j || n==g.k;
                    })) recovered=true;
                }
            }
        }
    }
    return recovered;
}

void check_planted_split() {
    // Directly sum the 52 partner residues, then recover their seven-prime complement.
    auto id=[](int p){return Id(std::lower_bound(primes.begin(),primes.end(),p)-primes.begin());};
    const Group& one=groups.at(1);
    auto in=std::find_if(one.insert.begin(),one.insert.end(),[&](const Choice& s){return s.has(id(293));});
    if (in==one.insert.end()) throw std::runtime_error("control insertion missing");
    auto end=one.omit.begin()+in->compatible;
    auto o=std::find_if(one.omit.begin(),end,[&](const Choice& s){return s.has(id(233));});
    if (o==end) throw std::runtime_error("control omission missing");
    Group domain{1,{*o},{*in}};
    domain.insert[0].compatible=1;
    std::vector<Id> partner;
    for (int i=0;i<baseline;++i) {
        int p=primes[i];
        if (p!=2 && p!=3 && p!=11 && p!=29 && p!=71 && p!=193 && p!=233) partner.push_back(Id(i));
    }
    Counts counts;
    if (partner.size()!=52 || !search({id(2),id(3),id(11),id(29)},{domain},counts,partner))
        throw std::runtime_error("failed to recover planted split");
}

void count_opposite_bases() {
    constexpr int limit=1'000'000;
    constexpr i64 unit=i64(1)<<60;
    std::vector<bool> prime(limit+1,true);
    for (int p=2;p*p<=limit;++p) if (prime[p])
        for (int i=p*p;i<=limit;i+=p) prime[i]=false;
    std::vector<int> changes(limit+2);
    std::vector<i64> weight;
    i64 initial=0, ambiguous=0;
    for (int p:primes) weight.push_back(unit/p);
    for (int j=0;j<baseline;++j) initial+=weight[j];
    auto upper=[&](i64 gap){return gap<=0 ? limit : int(std::min<i64>(limit,unit/gap));};
    for (const auto& group:groups) {
        auto mass=[&](const Choice& s){
            i64 sum=0;
            for (int k=0;k<group.h;++k) sum+=weight[s.ids[k]];
            return sum;
        };
        std::vector<i64> losses;
        for (const auto& o:group.omit) losses.push_back(mass(o));
        for (const auto& in:group.insert) {
            int first=std::max(311,1+(group.h ? primes[in.ids[group.h-1]] : 277));
            i64 gap=2*unit-initial-mass(in);
            for (int j=0;j<in.compatible;++j) {
                i64 deficit=gap+losses[j];
                int lo=upper(deficit), hi=upper(deficit-59);
                if (lo>=first) { ++changes[first]; --changes[lo+1]; }
                for (int q=std::max(first,lo+1);q<=hi;++q) if (prime[q]) {
                    // Extend the exact binary expansion until its sign is determined.
                    ++ambiguous;
                    std::vector<int> ps{q};
                    for (int i=0;i<int(primes.size());++i)
                        if (i<baseline ? !group.omit[j].has(i) : in.has(i)) ps.push_back(primes[i]);
                    std::vector<i64> rem(ps.size(),1);
                    i64 balance=-2;
                    do {
                        balance*=i64(1)<<30;
                        for (int i=0;i<int(ps.size());++i) {
                            i64 digit=rem[i]<<30;
                            balance+=digit/ps[i]; rem[i]=digit%ps[i];
                        }
                    } while (balance<0 && balance>-60);
                    if (balance>=0) { ++changes[q]; --changes[q+1]; }
                }
            }
        }
    }
    int active=0, start=311;
    i64 total=0;
    for (int q=311;q<=limit;++q) {
        active+=changes[q];
        if (prime[q]) total+=active;
        if (q==389 || q==1000 || q==10000 || q==100000 || q==limit) {
            std::cout<<start<<".."<<q<<" opposite-side supports "<<total<<'\n';
            start=q+1; total=0;
        }
    }
    std::cout<<"Mass comparisons requiring extra precision "<<ambiguous<<std::endl;
}

void screen_opposite(int low,int high,const std::string& output,bool all_splits,int core_bits=0,int fixed=0,
                     bool same=false,bool below_two=false) {
    farey::check_known_fractions();
    using farey::wide;
    constexpr wide W=farey::unit;
    std::ofstream pending(output);
    if (!pending) throw std::runtime_error("cannot open residual support file");
    std::vector<bool> sieve(high+1,true);
    for (int p=2;p*p<=high;++p) if (sieve[p])
        for (int j=p*p;j<=high;j+=p) sieve[j]=false;
    std::vector<int> qs;
    std::vector<wide> q_weight, weights128;
    for (int q=low;q<=high;++q) if (sieve[q]) {
        qs.push_back(q); q_weight.push_back(W/unsigned(q));
    }
    wide initial=0;
    constexpr int modulus=65521;
    int initial_product=1, initial_sum=0;
    std::vector<int> inv;
    for (int i=0;i<int(primes.size());++i) {
        weights128.push_back(W/unsigned(primes[i]));
        inv.push_back(inverse(primes[i],modulus));
        if (i<baseline) {
            initial+=weights128.back();
            initial_product=initial_product*primes[i]%modulus;
            initial_sum=(initial_sum+inv[i])%modulus;
        }
    }
    auto mass=[&](const Choice& s,int h){
        wide sum=0;
        for (int j=0;j<h;++j) sum+=weights128[s.ids[j]];
        return sum;
    };
    std::vector<int> prefix_inv, prefix_q;
    int initial_shift=0, square=fixed*fixed;
    if (fixed) {
        initial_shift=residue(i64(fixed)*inverse(fixed==2 ? 1 : fixed/2+2,square),square);
        for (int i=0;i<int(primes.size());++i) {
            prefix_inv.push_back(fixed%primes[i] ? inverse(primes[i],square) : 0);
            if (i<baseline) initial_shift-=prefix_inv.back();
        }
        for (int q:qs) prefix_q.push_back(inverse(q,square));
    }
    const wide mass_slack=fixed ? W/10'000'000'000ULL/10'000'000'000ULL+1 : 0;
    struct Job { int h,insert,start; };
    std::vector<Job> jobs;
    std::vector<std::vector<wide>> losses(groups.size());
    for (const auto& g:groups) {
        for (const auto& o:g.omit) losses[g.h].push_back(mass(o,g.h));
        for (int i=0;i<int(g.insert.size());++i)
            for (int j=0;j<g.insert[i].compatible;j+=32) jobs.push_back({g.h,i,j});
    }
#ifdef ERDOS307_GMP
    using core_interval::Mass;
    core_interval::Limits precision{};
    Mass precise_initial{};
    std::vector<Mass> precise_weights,precise_q;
    std::vector<std::vector<Mass>> precise_losses(groups.size());
    auto precise_mass=[&](const Choice& s,int h){
        Mass sum{};
        for (int j=0;j<h;++j) sum=core_interval::add(sum,precise_weights[s.ids[j]]);
        return sum;
    };
    if (core_bits) {
        precision=core_interval::limits(core_bits,low,primes,same ? high : 0);
        core_interval::check_known_fractions(precision);
        if (fixed) prefix_interval::check_controls(precision,fixed,primes,low,same);
        for (int p:primes) precise_weights.push_back(core_interval::weight(p));
        for (int i=0;i<baseline;++i) precise_initial=core_interval::add(precise_initial,precise_weights[i]);
        for (int q:qs) precise_q.push_back(core_interval::weight(q));
        for (const auto& g:groups) for (const auto& o:g.omit) precise_losses[g.h].push_back(precise_mass(o,g.h));
    }
#endif
    std::atomic<unsigned> next{0};
    unsigned threads=std::max(1u,std::min(12u,std::thread::hardware_concurrency()));
    std::vector<i64> tested(threads), retained(threads);
    std::vector<std::thread> workers;
    for (unsigned thread=0;thread<threads;++thread) workers.emplace_back([&,thread]{
#ifdef ERDOS307_GMP
        prefix_interval::Divisors divisors;
        if (fixed) {
            mpz_set_ui(divisors.baseline,1);
            for (int i=0;i<baseline;++i) if (fixed%primes[i]) mpz_mul_ui(divisors.baseline,divisors.baseline,primes[i]);
        }
#endif
        for (;;) {
            unsigned index=next++;
            if (index>=jobs.size()) break;
            const auto job=jobs[index];
            const auto& group=groups[job.h];
            const auto& in=group.insert[job.insert];
            wide inserted=initial+mass(in,job.h);
#ifdef ERDOS307_GMP
            Mass precise_inserted{};
            if (core_bits) precise_inserted=core_interval::add(precise_initial,precise_mass(in,job.h));
#endif
            int largest=job.h ? primes[in.ids[job.h-1]] : 277;
            auto first=std::upper_bound(qs.begin(),qs.end(),largest)-qs.begin();
            for (int j=job.start;j<std::min(job.start+32,in.compatible);++j) {
                const auto& o=group.omit[j];
                wide base=inserted-losses[job.h][j];
                if (below_two && base>=2*W) continue; // Each retained prime weight was rounded down.
                auto end=std::partition_point(q_weight.begin()+first,q_weight.end(),
                           [&](wide v){return base+v+60+mass_slack>2*W;})-q_weight.begin();
                if (first==end) continue;
                if (fixed && (o.has(0) || (fixed!=2 && o.has(fixed==6 ? 1 : 2))))
                    throw std::runtime_error("fixed prime missing from bounded base");
                const u64 coefficient=all_splits ? 3100 : 366;
                wide cap_estimate=coefficient;
                int used=0;
                for (int k=job.h-1;k>=0 && used<5;--k,++used) cap_estimate*=primes[in.ids[k]];
                for (int k=baseline-1;used<5;--k)
                    if (!o.has(k)) {cap_estimate*=primes[k]; ++used;}
                u64 cap=u64(std::min(cap_estimate,wide(coefficient*1587*606*461*400*366)));
                wide threshold=W/(2*cap);
                u64 base_product=initial_product;
                int base_sum=initial_sum;
                if (all_splits) for (int k=0;k<job.h;++k) {
                    base_product=base_product*inv[o.ids[k]]%modulus*primes[in.ids[k]]%modulus;
                    base_sum+=inv[in.ids[k]]-inv[o.ids[k]];
                }
                u64 base_derivative=base_product*residue(base_sum,modulus)%modulus;
                if (all_splits && job.insert==0 && j<3) {
                    u64 checked=1, derivative=0;
                    for (int i=0;i<int(primes.size());++i) if (i<baseline ? !o.has(i) : in.has(i)) {
                        derivative=(derivative*primes[i]+checked)%modulus;
                        checked=checked*primes[i]%modulus;
                    }
                    if (checked!=base_product || derivative!=base_derivative)
                        throw std::runtime_error("modular product-rule check failed");
                }
                std::vector<int> possible;
                int shift=initial_shift;
                if (fixed) for (int i=0;i<job.h;++i) shift+=prefix_inv[o.ids[i]]-prefix_inv[in.ids[i]];
#ifdef ERDOS307_GMP
                Mass precise_base{};
                if (core_bits) precise_base=core_interval::sub(precise_inserted,precise_losses[job.h][j]);
                if (fixed) {
                    mpz_set(divisors.base,divisors.baseline);
                    for (int i=0;i<job.h;++i) {
                        mpz_divexact_ui(divisors.base,divisors.base,primes[o.ids[i]]);
                        mpz_mul_ui(divisors.base,divisors.base,primes[in.ids[i]]);
                    }
                }
#endif
                for (auto k=first;k<end;++k) {
#ifdef ERDOS307_GMP
                    if (core_bits) {
                        Mass total=core_interval::add(precise_base,precise_q[k]);
                        bool excluded=fixed ? !prefix_interval::possible_core(total,precision,fixed,residue(shift-(same ? 0 : prefix_q[k]),square),
                            [&](wide v){return divisors.contains(v,same ? 0 : qs[k]);},same ? precise_q[k] : Mass{},below_two)
                            : mpn_cmp(total.data(),core_interval::denominator.data(),4)>=0 &&
                              core_interval::exclude(core_interval::sub(total,core_interval::denominator),precision);
                        if (!excluded)
                            possible.push_back(qs[k]);
                        continue;
                    }
#endif
                    wide total=base+q_weight[k];
                    farey::Fraction candidate;
                    if (total>=2*W && farey::exclude(total-2*W,cap,threshold,all_splits ? &candidate : nullptr))
                        continue;
                    if (candidate.denominator) {
                        u64 a=candidate.numerator%modulus, b=candidate.denominator%modulus;
                        u64 aa=a*a%modulus, bb=b*b%modulus;
                        u64 product=base_product*qs[k]%modulus;
                        u64 slope=(base_derivative*qs[k]+base_product)%modulus;
                        u64 value=(product*(aa+bb)+modulus-(slope*a*b)%modulus)%modulus;
                        if (value!=aa*aa%modulus && value!=bb*bb%modulus) continue;
                    }
                    possible.push_back(qs[k]);
                }
                tested[thread]+=end-first;
                retained[thread]+=possible.size();
                if (!possible.empty()) {
                    std::lock_guard<std::mutex> lock(output_mutex);
                    for (int k=0;k<job.h;++k) pending<<primes[o.ids[k]]<<' ';
                    pending<<"| ";
                    for (int k=0;k<job.h;++k) pending<<primes[in.ids[k]]<<' ';
                    pending<<"|";
                    for (int q:possible) pending<<' '<<q;
                    pending<<'\n';
                }
            }
        }
    });
    for (auto& t:workers) t.join();
    pending.close();
    if (!pending) throw std::runtime_error("failed to write residual support file");
    i64 count=0, survivors=0;
    for (unsigned i=0;i<threads;++i) { count+=tested[i]; survivors+=retained[i]; }
    std::cout<<low<<".."<<high<<" screened "<<count<<", exact checks "<<survivors<<std::endl;
}

void eleven_same() {
    constexpr int c=2*7*11*13, mod=c*c;
    const Four fixed{0,3,4,5};
    if (primes[fixed[1]]!=7 || primes[fixed[2]]!=11 || primes[fixed[3]]!=13)
        throw std::runtime_error("eleven-prime prefix");
    int derivative=0, prefix_weight=0;
    u64 fixed_mask=0;
    for (Id i:fixed) {derivative+=c/primes[i]; prefix_weight+=weights[i]; fixed_mask|=u64(1)<<i;}
    int target=residue(i64(c)*inverse(derivative,mod),mod);
    std::vector<int> inv(primes.size()), sums{0}, heads(mod,-1);
    i64 offset=-target;
    for (int i=0;i<int(primes.size());++i) {
        if (c%primes[i]) inv[i]=inverse(primes[i],mod);
        if (i<baseline) offset+=inv[i];
        sums.push_back(sums.back()+weights[i]);
    }
    // The other five core primes are ordered. All nine floors plus 1/x lose fewer than ten units.
    const int extra=10+(mass_scale+310)/311;
    using Five=std::array<Id,5>;
    struct Core {Five free; int next;};
    std::vector<Core> cores;
    Five free{};
    auto enumerate=[&](auto&& visit, int i, int used, int mass, i64 row)->void{
        if (used==5) {
            int key=residue(row,mod);
            cores.push_back({free,heads[key]}); heads[key]=int(cores.size())-1;
            return;
        }
        int left=5-used;
        for (;i+left<=int(primes.size());++i) {
            int upper=mass+sums[i+left]-sums[i]+extra;
            if (i64(upper)*1000<i64(mass_scale)*926) break;
            free[used]=Id(i);
            visit(visit,i+1,used+1,mass+weights[i],row+inv[i]);
        }
    };
    enumerate(enumerate,6,0,prefix_weight,0);
    i64 splits=0, first_row=0, second_row=0;
    for (const auto& group:groups) {
        std::vector<int> losses;
        for (const auto& o:group.omit)
            losses.push_back(o.bits[0]&fixed_mask ? -1 : set_residue(o,group.h,inv,mod));
        for (const auto& in:group.insert) {
            int gain=residue(offset+set_residue(in,group.h,inv,mod),mod);
            for (int j=0;j<in.compatible;++j) {
                const auto& o=group.omit[j];
                if (losses[j]<0) continue;
                int key=gain-losses[j];
                if (key<0) key+=mod;
                auto member=[&](int i){return i<baseline ? !o.has(i) : in.has(i);};
                for (int k=heads[key];k>=0;k=cores[k].next) {
                    const Five& g=cores[k].free;
                    if (!std::all_of(g.begin(),g.end(),member)) continue;
                    ++splits;
                    auto row=[&](Id p){
                        const auto& local=inverse_square[p];
                        i64 value=base_residues[p]-primes[p];
                        for (Id t:fixed) value-=local[t];
                        for (Id t:g) value-=local[t];
                        for (int t=0;t<group.h;++t) value+=local[in.ids[t]]-local[o.ids[t]];
                        return value%(primes[p]*primes[p])==0;
                    };
                    if (splits<=8) {
                        i64 check=0, individual=0;
                        for (int i=0;i<int(primes.size());++i) if (member(i) && c%primes[i] &&
                               std::find(g.begin(),g.end(),i)==g.end()) {
                            check+=inv[i]; individual+=inverse_square[g.back()][i];
                        }
                        int p=primes[g.back()];
                        if (check%mod!=target || (individual%(p*p)==p)!=row(g.back()))
                            throw std::runtime_error("independent eleven-prime row check failed");
                    }
                    if (!row(g[4])) continue;
                    ++first_row;
                    if (!row(g[3])) continue;
                    ++second_row;
                    if (!row(g[2]) || !row(g[1]) || !row(g[0])) continue;
                    std::cout<<"Core";
                    for (Id i:fixed) std::cout<<' '<<primes[i];
                    for (Id i:g) std::cout<<' '<<primes[i];
                    std::cout<<" | base";
                    for (int i=0;i<int(primes.size());++i) if (member(i)) std::cout<<' '<<primes[i];
                    std::cout<<std::endl;
                    throw std::runtime_error("check this split with the exact tail equations");
                }
            }
        }
    }
    if (splits<8) throw std::runtime_error("eleven-prime row controls were not exercised");
    std::cout<<"Nine-prime cores "<<cores.size()<<", modular splits "<<splits
             <<", fifth row "<<first_row<<", sixth row "<<second_row<<", integral products and sums 0"<<std::endl;
}

#include "size61_eleven_high.hpp"
#ifdef ERDOS307_GMP
#include "size61_eleven_opposite.hpp"
#endif

int main(int argc, char** argv) {
    if (argc==2 && std::string(argv[1])=="--sixteen-same") {
        lower_tail=1001;
        prepare();
        eleven_high::run(16);
        return 0;
    }
    if (argc==3 && std::string(argv[1])=="--count-tail-bases") {
        int cutoff=std::stoi(argv[2]);
        if (cutoff<4000) return 2;
        // The two deleted reciprocals sum to less than 2/cutoff.
        lower_tail=cutoff/2;
        prepare();
        i64 count=0;
        for (const auto& group:groups)
            for (const auto& in:group.insert) count+=in.compatible;
        std::cout<<"With second-largest prime above "<<cutoff<<", at most "<<count<<" bases"<<std::endl;
        return 0;
    }
    if (argc==5 && std::string(argv[1])=="--high-same-prefix") {
        int size=std::stoi(argv[2]),second=std::stoi(argv[3]),third=std::stoi(argv[4]);
        if (size<13 || size>15 || second<3 || second>=third || third>277) return 2;
        lower_tail=1'000'000;
        prepare();
        if (!std::binary_search(primes.begin(),primes.end(),second) ||
            !std::binary_search(primes.begin(),primes.end(),third) || (size==14 && second==3)) return 2;
        eleven_high::run(size,second,third);
        return 0;
    }
    if (argc==2 && (std::string(argv[1])=="--eleven-large-same" || std::string(argv[1])=="--twelve-large-same")) {
        lower_tail=1'000'000;
        prepare();
        eleven_high::run(std::string(argv[1])=="--eleven-large-same" ? 11 : 12);
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--eleven-same") {
        prepare();
        eleven_same();
        return 0;
    }
#ifdef ERDOS307_GMP
    bool below_two=argc>=2 && std::string(argv[1])=="--screen-below-two";
    if ((below_two && (argc==7 || (argc==8 && std::string(argv[7])=="--same"))) ||
        (argc==7 && std::string(argv[1])=="--screen-prefix") ||
        (argc==6 && std::string(argv[1])=="--screen-same-prefix")) {
        bool same=argc==6 || argc==8;
        int low=std::stoi(argv[2]),high=std::stoi(argv[3]),bits=std::stoi(argv[5]),r=argc==6 ? 1 : std::stoi(argv[6]);
        if (argc!=6 && r!=3 && r!=5) return 2;
        if (below_two) {
            if (low<=1'000'000 || high<low || high>113'698'668 || bits<80 || bits>92) return 2;
        } else if (low<311 || high<low || high>1'000'000 ||
                   (same ? (bits<80 || bits>89) : (bits<90 || bits>103))) return 2;
        lower_tail=low;
        prepare();
        try {
            screen_opposite(low,high,argv[4],false,bits,2*r,same,below_two);
        } catch (const std::exception& error) {
            std::cerr<<error.what()<<std::endl;
            return 1;
        }
        return 0;
    }
    if (argc>=6 && argc<=8 && std::string(argv[1])=="--high-opposite-prefix") {
        int size=std::stoi(argv[3]),second=std::stoi(argv[4]),third=std::stoi(argv[5]);
        int fourth_min=argc>=7 ? std::stoi(argv[6]) : 0;
        int fourth_max=argc==8 ? std::stoi(argv[7]) : 277;
        if (size<13 || size>16 || second<3 || second>=third || third>277 ||
            fourth_min<0 || fourth_min>fourth_max || fourth_max>277) return 2;
        lower_tail=1'000'000;
        prepare();
        if (!std::binary_search(primes.begin(),primes.end(),second) ||
            !std::binary_search(primes.begin(),primes.end(),third) || (size%2==0 && second==3)) return 2;
        eleven_opposite::run(argv[2],size,second,third,fourth_min,fourth_max);
        return 0;
    }
    if ((argc==4 || argc==5) && std::string(argv[1])=="--eleven-large-opposite") {
        int second=std::stoi(argv[3]),third=argc==5 ? std::stoi(argv[4]) : 0;
        if (second!=3 && second!=5) return 2;
        lower_tail=1'000'000;
        prepare();
        eleven_opposite::run(argv[2],11,second,third);
        return 0;
    }
    if ((argc==3 || argc==4) && std::string(argv[1])=="--twelve-large-opposite") {
        lower_tail=1'000'000;
        prepare();
        eleven_opposite::run(argv[2],12,5,argc==4 ? std::stoi(argv[3]) : 0);
        return 0;
    }
    if ((argc==5 || argc==6) && std::string(argv[1])=="--screen-large-core") {
        int low=std::stoi(argv[2]),high=std::stoi(argv[3]);
        int bits=argc==6 ? std::stoi(argv[5]) : 88;
        if (low<311 || high<low || high>1'000'000 || (bits!=88 && (bits<91 || bits>94))) return 2;
        lower_tail=low;
        prepare();
        screen_opposite(low,high,argv[4],false,bits);
        return 0;
    }
#endif
    if (argc==5 && (std::string(argv[1])=="--screen-opposite" || std::string(argv[1])=="--screen-all")) {
        int low=std::stoi(argv[2]),high=std::stoi(argv[3]);
        if (low<311 || high<low || high>1'000'000) return 2;
        lower_tail=low;
        prepare();
        screen_opposite(low,high,argv[4],std::string(argv[1])=="--screen-all");
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--count-opposite") {
        prepare();
        count_opposite_bases();
        return 0;
    }
    if (argc==2) lower_tail=std::stoi(argv[1]);
    if (argc>2 || lower_tail<311 || lower_tail>1'000'000) return 2;
    prepare();
    check_planted_split();
    i64 bases=0;
    for (const auto& g:groups) for (const auto& in:g.insert) bases+=in.compatible;
    std::vector<Four> prefixes;
    for (int p:{1,2}) for (int q=p+1;q+4<int(primes.size());++q) {
        if (p==2 && primes[q]!=7) continue;
        for (int r=q+1;r+3<int(primes.size()) && primes[r]<=450;++r) {
            int w=weights[0]+weights[p]+weights[q]+weights[r];
            int upper=w+weights[r+1]+weights[r+2]+weights[r+3]+8+(mass_scale+lower_tail-1)/lower_tail;
            if (i64(upper)*1000<i64(mass_scale)*926) break;
            if (i64(w)*100<=i64(mass_scale)*108)
                prefixes.push_back({0,Id(p),Id(q),Id(r)});
        }
    }
    i64 h55=0;
    for (int i=0;i<55;++i) h55+=(scale+primes[i]-1)/primes[i];
    if (h55+4*((scale+450-1)/450)+(scale+310)/311+1>=2*scale)
        throw std::runtime_error("fourth-largest rank bound");
    std::cout<<"Bases "<<bases<<", triples "<<triples.size()<<", prefix tasks "<<prefixes.size()<<std::endl;
    unsigned threads=std::max(1u,std::min(4u,std::thread::hardware_concurrency()));
    std::vector<Counts> totals(threads);
    std::vector<std::thread> workers;
    std::atomic<unsigned> next{0};
    for (unsigned n=0;n<threads;++n) workers.emplace_back([&,n]{
        for (;;) {
            unsigned i=next++;
            if (i>=prefixes.size()) break;
            search(prefixes[i],groups,totals[n]);
        }
    });
    for (auto& thread:workers) thread.join();
    Counts sum;
    for (const auto& n:totals) {
        sum.prefixes+=n.prefixes; sum.tested+=n.tested; sum.splits+=n.splits;
        sum.fifth+=n.fifth; sum.sixth+=n.sixth; sum.integral+=n.integral;
    }
    std::cout<<"Nonempty tables "<<sum.prefixes<<", base lookups "<<sum.tested
             <<", compatible splits "<<sum.splits<<", fifth row "<<sum.fifth
             <<", sixth row "<<sum.sixth<<", integral coefficients "<<sum.integral<<std::endl;
    return 0;
}
