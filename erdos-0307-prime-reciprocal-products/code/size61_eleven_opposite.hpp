// The high-tail mass windows come from the independent exact Python enumeration.
#include <deque>

namespace eleven_opposite {
using farey::wide;
constexpr u64 unit=u64(1)<<60;
struct Base {
    mpz_t product,derivative;
    u64 missing=0,total=0;
    std::array<Id,5> extras{};
    Base() {mpz_inits(product,derivative,nullptr);}
    ~Base() {mpz_clears(product,derivative,nullptr);}
    Base(const Base&)=delete;
};
struct Query { u64 low,high,weight; unsigned base,mask; };
struct Entry { u64 weight,mask; };
struct Counts { u64 prefixes=0,entries=0,matches=0,exact=0,integral_q=0,pairs=0; };
struct Work {
    mpz_t a,da,b,db,k,tmp,q,x;
    Work() {mpz_inits(a,da,b,db,k,tmp,q,x,nullptr);}
    ~Work() {mpz_clears(a,da,b,db,k,tmp,q,x,nullptr);}
};
using Queries=std::array<std::vector<Query>,6>;
std::array<u64,60> sums{};
u64 certified_center(u64 v) {
    if (v<15*unit/16 || v>unit+unit/16) return unit;
    i64 delta=i64(v)-i64(unit);
    double d=double(delta);
    u64 g=u64(d*d/double(i64(v)));
    wide absolute=wide(delta<0 ? -delta : delta), square=absolute*absolute, center=wide(g)*v;
    return (square>=center ? square-center : center-square)<=wide(4)*v ? g : unit;
}

bool misses_reciprocal(u64 g,u64 total) {
    i64 h=i64(g)-(i64(total)-i64(2*unit));
    if (g==unit || h<=16 || h>=i64(unit)) return false;
    u64 m=unit/u64(h), rem=unit-m*u64(h);
    // Any integer tail would have |unit/q - h| < 12.
    return rem>12*m && u64(h)-rem>12*(m+1);
}

void read(const std::string& path,std::deque<Base>& bases,Queries& queries) {
    std::ifstream in(path);
    if (!in) throw std::runtime_error("cannot open the high-tail bases");
    std::string product,derivative;
    std::vector<std::pair<u64,u64>> expected,seen;
    for (const auto& group:groups) for (const auto& in:group.insert) {
        u64 extra_key=0;
        for (int j=0;j<group.h;++j) extra_key=(extra_key<<8)|in.ids[j];
        for (int j=0;j<in.compatible;++j) expected.emplace_back(group.omit[j].bits[0],extra_key);
    }
    mpz_t m,dm;
    mpz_inits(m,dm,nullptr);
    while (in>>product>>derivative) {
        bases.emplace_back();
        Base& b=bases.back();
        int count=0,windows=0;
        in>>b.total>>b.missing>>count;
        if (count<0 || count>5 || mpz_set_str(b.product,product.c_str(),10) ||
            mpz_set_str(b.derivative,derivative.c_str(),10)) throw std::runtime_error("invalid base");
        mpz_set_ui(m,1); mpz_set_ui(dm,0);
        auto attach=[&](int p){mpz_mul_ui(dm,dm,p); mpz_add(dm,dm,m); mpz_mul_ui(m,m,p);};
        for (int i=0;i<baseline;++i) if (!((b.missing>>i)&1)) attach(primes[i]);
        u64 extra_key=0;
        for (int j=0;j<count;++j) {
            int p=0; in>>p;
            auto i=std::lower_bound(primes.begin(),primes.end(),p);
            if (i==primes.end() || *i!=p || i-primes.begin()<baseline)
                throw std::runtime_error("invalid high prime");
            b.extras[j]=Id(i-primes.begin());
            extra_key=(extra_key<<8)|b.extras[j];
            attach(p);
        }
        seen.emplace_back(b.missing,extra_key);
        if (mpz_cmp(m,b.product) || mpz_cmp(dm,b.derivative)) throw std::runtime_error("base identity mismatch");
        mpz_mul_2exp(dm,dm,60);
        mpz_fdiv_q(dm,dm,m);
        if (mpz_getlimbn(dm,0)!=b.total) throw std::runtime_error("base mass mismatch");
        in>>windows;
        if (windows<0 || windows>2) throw std::runtime_error("invalid mass window count");
        for (int w=0;w<windows;++w) {
            u64 low=0,high=0; in>>low>>high;
            for (unsigned mask=0;mask<(1u<<count);++mask) {
                u64 weight=0; int length=0;
                for (int i=0;i<count;++i) if (mask&(1u<<i)) {
                    weight+=unit/primes[b.extras[i]]; ++length;
                }
                queries[length].push_back({low-weight,high-weight,weight,unsigned(bases.size()-1),mask});
            }
        }
        if (!in) throw std::runtime_error("truncated high-tail base");
    }
    mpz_clears(m,dm,nullptr);
    std::sort(expected.begin(),expected.end());
    std::sort(seen.begin(),seen.end());
    if (bases.size()!=50108 || expected!=seen) throw std::runtime_error("incomplete high-tail base list");
    for (auto& q:queries) std::sort(q.begin(),q.end(),[](auto& a,auto& b){return a.low<b.low;});
}

int word_bits(u64 n) {
    mp_limb_t word=n;
    return n ? int(mpn_sizeinbase(&word,1,2)) : 0;
}

bool permits_integer(u64 v,u64 total) {
    u64 delta=v>unit ? v-unit : unit-v;
    wide c=wide(delta)*delta;
    if (total>=2*unit) {
        wide subtract=wide(total-2*unit)*v;
        if (c<=subtract) return true;
        c-=subtract;
    } else c+=wide(2*unit-total)*v;
    wide error=wide(8)*v, numerator=wide(unit)*v;
    if (c<=error) return true;
    double estimate=farey::as_double(numerator)/farey::as_double(c);
    if (!(estimate>0 && estimate<0x1p61)) return true;
    u64 m=u64(estimate);
    wide upper=c+error;
    int bits=u64(upper>>64) ? 64+word_bits(u64(upper>>64)) : word_bits(u64(upper));
    if (bits+word_bits(m+1)>128) return true;
    // Any integer tail would lie strictly between m and m+1 under these two inequalities.
    return !(m*upper<numerator && (m+1)*(c-error)>numerator);
}

void check(const Base& b,u64 mask,unsigned extra_mask,Work& w,Counts& counts) {
    wide a=1,da=0;
    auto attach=[&](int p){da=da*p+a; a*=p;};
    u64 selected=mask;
    while (selected) {
        u64 bit=selected&-selected;
        attach(primes[word_bits(bit)-1]);
        selected^=bit;
    }
    for (int i=0;i<5;++i) if (extra_mask&(1u<<i)) attach(primes[b.extras[i]]);
    auto set=[](mpz_t z,wide value){
        u64 words[2]{u64(value),u64(value>>64)};
        mpz_import(z,2,-1,sizeof(u64),0,0,words);
    };
    set(w.a,a); set(w.da,da);
    mpz_divexact(w.b,b.product,w.a);
    mpz_set(w.db,b.derivative);
    mpz_submul(w.db,w.da,w.b);
    mpz_divexact(w.db,w.db,w.a);
    mpz_set(w.k,b.product);
    mpz_submul(w.k,w.da,w.db);
    if (mpz_sgn(w.k)<=0) return;
    mpz_mul(w.tmp,w.a,w.a);
    mpz_addmul(w.tmp,w.b,w.da);
    if (!mpz_divisible_p(w.tmp,w.k)) return;
    mpz_divexact(w.q,w.tmp,w.k);
    if (mpz_cmp_ui(w.q,1'000'000)<=0) return;
    ++counts.integral_q;
    mpz_mul(w.tmp,w.b,w.b);
    mpz_addmul(w.tmp,w.a,w.db);
    if (!mpz_divisible_p(w.tmp,w.k)) return;
    mpz_divexact(w.x,w.tmp,w.k);
    if (mpz_cmp(w.x,w.q)<=0) return;
    ++counts.pairs;
    std::lock_guard<std::mutex> lock(output_mutex);
    gmp_printf("Integer tails: a=%Zd b=%Zd x=%Zd q=%Zd\n",w.a,w.b,w.x,w.q);
}

void search(const std::vector<Id>& fixed,const std::deque<Base>& bases,const Queries& queries,int size,Counts& counts) {
    u64 fixed_mass=0,fixed_mask=0;
    for (Id i:fixed) {fixed_mass+=unit/primes[i]; fixed_mask|=u64(1)<<i;}
    ++counts.prefixes;
    Work work;
    for (int high=0;high<=5;++high) {
        u64 low=u64(wide(unit)*951/1000)-(size-1)-high*(unit/281+1);
        u64 limit=u64(wide(unit)*1050/1000);
        std::vector<Entry> table;
        auto scan=[&] {
            if (table.empty()) return;
            counts.entries+=table.size();
            std::sort(table.begin(),table.end(),[](auto a,auto b){return a.weight<b.weight;});
            std::vector<u64> centers;
            if (!high) {
                centers.reserve(table.size());
                for (const auto& e:table) centers.push_back(certified_center(e.weight));
            }
            size_t start=0;
            for (const auto& q:queries[high]) {
                const Base& b=bases[q.base];
                if (fixed_mask&b.missing || q.high<table.front().weight) continue;
                // The shared windows allow ten floors. A larger core loses up to size-11 more.
                u64 low_weight=q.low-(size-11);
                while (start<table.size() && table[start].weight<low_weight) ++start;
                if (start==table.size()) break;
                for (size_t i=start;i<table.size() && table[i].weight<=q.high;++i) {
                    if (table[i].mask&b.missing) continue;
                    ++counts.matches;
                    u64 v=table[i].weight+q.weight;
                    if (misses_reciprocal(high ? certified_center(v) : centers[i],b.total)
                        || !permits_integer(v,b.total)) continue;
                    ++counts.exact;
                    check(b,table[i].mask|fixed_mask,q.mask,work,counts);
                }
            }
            table.clear();
        };
        auto enumerate=[&](auto&& visit,int start,int left,u64 weight,u64 mask)->void {
            if (start+left>baseline || weight+sums[start+left]-sums[start]<low ||
                weight+sums[baseline]-sums[baseline-left]>limit) return;
            if (!left) {
                table.push_back({weight,mask});
                if (table.size()==(1u<<21)) scan();
                return;
            }
            for (int i=start;i+left<=baseline;++i)
                visit(visit,i+1,left-1,weight+unit/primes[i],mask|(u64(1)<<i));
        };
        enumerate(enumerate,fixed.back()+1,size-1-int(fixed.size())-high,fixed_mass,0);
        scan();
    }
}

void run(const std::string& path,int size,int second,int third,int fourth_min=0,int fourth_max=277) {
    for (int i=0;i<baseline;++i) sums[i+1]=sums[i]+unit/primes[i];
    for (u64 v:{unit-unit/27,unit+unit/119}) for (u64 q:{1'000'003ULL,100'000'007ULL,1'000'000'000'039ULL}) {
        u64 delta=v>unit ? v-unit : unit-v;
        u64 total=2*unit+u64(wide(delta)*delta/v)-unit/q;
        for (i64 shift:{-7,0,7})
            if (misses_reciprocal(certified_center(v),u64(i64(total)+shift)) ||
                !permits_integer(v,u64(i64(total)+shift)))
                throw std::runtime_error("lost a planted integer tail");
    }
    std::deque<Base> bases;
    Queries queries;
    read(path,bases,queries);
    std::vector<std::vector<Id>> prefixes;
    // At sixteen at least ten ordinary primes are baseline primes. Six fixed primes distribute the largest sectors.
    int fixed_count=size==16 ? 6 : 4;
    Id s=Id(std::lower_bound(primes.begin(),primes.end(),second)-primes.begin());
    for (int r=third ? int(s)+1 : std::max(3,int(s)+1);r+1<baseline;++r) for (int t=r+1;t<baseline;++t) {
        if ((third && primes[r]!=third) || primes[t]<fourth_min || primes[t]>fourth_max) continue;
        Id first=size%2 ? 0 : 1;
        std::vector<Id> prefix{first,s,Id(r),Id(t)};
        auto extend=[&](auto&& visit,u64 mass)->void {
            int start=prefix.back()+1, left=size-1-int(prefix.size());
            u64 upper=mass+left*(unit/primes[start])+size-1;
            if (wide(upper)*1000<951*wide(unit)) return;
            if (int(prefix.size())==fixed_count) {prefixes.push_back(prefix); return;}
            for (int i=start;i<baseline;++i) {
                prefix.push_back(Id(i));
                visit(visit,mass+unit/primes[i]);
                prefix.pop_back();
            }
        };
        extend(extend,unit/primes[first]+unit/second+unit/primes[r]+unit/primes[t]);
    }
    std::atomic<unsigned> next{0};
    std::vector<Counts> totals(size==16 ? 8 : 4);
    std::vector<std::thread> workers;
    for (int i=0;i<int(totals.size());++i) workers.emplace_back([&,i]{
        for (;;) {
            unsigned n=next++;
            if (n>=prefixes.size()) break;
            search(prefixes[n],bases,queries,size,totals[i]);
        }
    });
    for (auto& t:workers) t.join();
    Counts total;
    for (auto r:totals) {
        total.prefixes+=r.prefixes; total.entries+=r.entries; total.matches+=r.matches;
        total.exact+=r.exact; total.integral_q+=r.integral_q; total.pairs+=r.pairs;
    }
    std::cout<<"Second core prime "<<second<<", third "<<third;
    if (fourth_min) std::cout<<", fourth >= "<<fourth_min;
    if (fourth_max<277) std::cout<<", fourth <= "<<fourth_max;
    std::cout<<", prefixes "<<total.prefixes
             <<", table entries "<<total.entries<<", mass and support "<<total.matches
             <<", exact divisions "<<total.exact<<", integral partner tails "<<total.integral_q
             <<", integral pairs "<<total.pairs<<std::endl;
}
}
