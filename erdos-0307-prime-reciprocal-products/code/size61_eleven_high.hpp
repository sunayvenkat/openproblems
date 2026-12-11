// Recover a short-side core when both largest primes lie on that side.
namespace eleven_high {
struct Row { u64 key,mask; int next; };
struct Table {
    std::vector<Row> rows;
    std::vector<int> heads;
    size_t bucket(u64 key) const { return (key^(key>>19))&(heads.size()-1); }
    void index() {
        size_t size=1;
        while (size<2*rows.size()) size*=2;
        heads.assign(size,-1);
        for (int j=0;j<int(rows.size());++j) {
            auto b=bucket(rows[j].key);
            rows[j].next=heads[b]; heads[b]=j;
        }
    }
};
struct Result { i64 tables=0,entries=0,lookups=0,splits=0,fifth=0,sixth=0,all=0; };

// Here p is small and coprime to mod, while the prefix square may exceed 32 bits.
i64 inv_mod(int p,i64 mod) {
    return (1+mod*(p-inverse(int(mod%p),p)))/p;
}

template<class Prefix>
void search(const Prefix& fixed,const std::vector<Group>& domain,int size,Result& result,
            const std::vector<Id>& planted={}) {
    int start=size==16 ? 11 : fixed.back()+1;
    int slots=size-2-int(fixed.size());
    int low=size==16 ? 942 : 951, high_mass=size==16 ? 1060 : 1050;
    int anchors=std::min(5,int(fixed.size()));
    auto first_anchor=fixed.end()-anchors;
    i64 c=1;
    u64 fixed_mask=0;
    int fixed_mass=0;
    for (Id i:fixed) {fixed_mask|=u64(1)<<i; fixed_mass+=weights[i];}
    for (auto it=first_anchor;it!=fixed.end();++it) c*=primes[*it];
    int dc=0;
    for (auto it=first_anchor;it!=fixed.end();++it) dc+=int(c/primes[*it]);
    i64 mod=c*c;
    std::vector<i64> inv(primes.size());
    for (int i=0;i<int(primes.size());++i)
        if (c%primes[i]) inv[i]=inv_mod(primes[i],mod);
    i64 target=c*inverse(int(dc%c),int(c));
    std::vector<int> targets=primes;
    if (!planted.empty()) {
        target=0;
        for (Id i:planted) target+=inv[i];
        for (int i=0;i<int(primes.size());++i) {
            i64 total=0;
            for (Id j:planted) total+=inverse_square[i][j];
            targets[i]=residue(total,primes[i]*primes[i]);
        }
    }
    i64 offset=-target;
    for (Id i:fixed) offset-=inv[i];
    std::array<int,60> sums{};
    for (int i=0;i<baseline;++i) {offset+=inv[i]; sums[i+1]=sums[i]+weights[i];}
    int max_high=0;
    for (const auto& group:domain) if (!group.insert.empty()) max_high=std::max(max_high,group.h);
    std::vector<Table> tables(max_high+1);
    auto scan=[&] {
        for (auto& table:tables) table.index();
        for (const auto& group:domain) {
            if (group.insert.empty()) continue;
            std::vector<i64> losses;
            for (const auto& o:group.omit) {
                i64 loss=0;
                for (int i=0;i<group.h;++i) loss+=inv[o.ids[i]];
                losses.push_back((o.bits[0]&fixed_mask) ? -1 : loss%mod);
            }
            for (const auto& in:group.insert) {
                i64 gain=offset;
                for (int i=0;i<group.h;++i) gain+=inv[in.ids[i]];
                for (int assignment=0;assignment<(1<<group.h);++assignment) {
                    std::array<Id,10> extras{};
                    int count=0;
                    i64 sum=gain;
                    for (int i=0;i<group.h;++i) if (assignment&(1<<i)) {
                        extras[count++]=in.ids[i]; sum-=inv[in.ids[i]];
                    }
                    const auto& table=tables[count];
                    if (table.rows.empty()) continue;
                    sum=(sum%mod+mod)%mod;
                    for (int j=0;j<in.compatible;++j) {
                        if (losses[j]<0) continue;
                        const auto& o=group.omit[j];
                        i64 key=sum-losses[j];
                        if (key<0) key+=mod;
                        ++result.lookups;
                        for (int idx=table.heads[table.bucket(key)];idx>=0;idx=table.rows[idx].next) {
                            const auto& entry=table.rows[idx];
                            if (entry.key!=u64(key) || (entry.mask&o.bits[0])) continue;
                            ++result.splits;
                            std::array<Id,14> free{};
                            int used=0;
                            for (int n=start;n<baseline;++n) if ((entry.mask>>n)&1) free[used++]=Id(n);
                            for (int n=0;n<count;++n) free[used++]=extras[n];
                            if (used!=slots) throw std::runtime_error("wrong core size");
                            auto matches=[&](Id p) {
                                const auto& row=inverse_square[p];
                                i64 v=base_residues[p]-targets[p];
                                for (Id i:fixed) v-=row[i];
                                for (int i=0;i<slots;++i) v-=row[free[i]];
                                for (int n=0;n<group.h;++n) v+=row[in.ids[n]]-row[o.ids[n]];
                                return v%(primes[p]*primes[p])==0;
                            };
                            if (!matches(free[slots-1])) continue;
                            ++result.fifth;
                            if (!matches(free[slots-2])) continue;
                            ++result.sixth;
                            if (!std::all_of(free.begin(),free.begin()+slots-2,matches) ||
                                !std::all_of(fixed.begin(),first_anchor,matches)) continue;
                            ++result.all;
                            if (planted.empty()) {
                                std::lock_guard<std::mutex> guard(output_mutex);
                                std::cout<<"Core";
                                for (Id i:fixed) std::cout<<' '<<primes[i];
                                for (int i=0;i<slots;++i) std::cout<<' '<<primes[free[i]];
                                std::cout<<" | base";
                                for (int n=0;n<int(primes.size());++n)
                                    if (n<baseline ? !o.has(n) : in.has(n)) std::cout<<' '<<primes[n];
                                std::cout<<std::endl;
                                throw std::runtime_error("verify the two integral tails for this split");
                            }
                        }
                    }
                }
            }
        }
        for (auto& table:tables) table.rows.clear();
    };
    bool nonempty=false;
    size_t pending=0;
    for (int high=0;high<=std::min(slots,max_high);++high) {
        auto& table=tables[high];
        auto enumerate=[&](auto&& visit,int start,int left,int mass,i64 key,u64 mask)->void {
            int extra=size-2+high*((mass_scale+280)/281);
            if (start+left>baseline || 1000LL*(mass+sums[start+left]-sums[start]+extra)<i64(low)*mass_scale ||
                1000LL*(mass+sums[baseline]-sums[baseline-left])>i64(high_mass)*mass_scale) return;
            if (!left) {
                nonempty=true;
                table.rows.push_back({u64(key%mod),mask,-1});
                ++result.entries;
                ++pending;
                if (size>=13 && pending==(1u<<21)) { scan(); pending=0; }
                return;
            }
            for (int i=start;i+left<=baseline;++i)
                visit(visit,i+1,left-1,mass+weights[i],key+inv[i],mask|(u64(1)<<i));
        };
        enumerate(enumerate,start,slots-high,fixed_mass,0,0);
    }
    if (pending) scan();
    if (nonempty) ++result.tables;
}

void run(int size,int required_second=0,int required_third=0) {
    auto id=[](int p){return Id(std::lower_bound(primes.begin(),primes.end(),p)-primes.begin());};
    const auto& one=groups.at(1);
    auto in=std::find_if(one.insert.begin(),one.insert.end(),[&](const Choice& s){return s.has(id(293));});
    if (in==one.insert.end()) throw std::runtime_error("planted insertion missing");
    auto end=one.omit.begin()+in->compatible;
    auto o=std::find_if(one.omit.begin(),end,[&](const Choice& s){return s.has(id(233));});
    if (o==end) throw std::runtime_error("planted omission missing");
    Group control{1,{*o},{*in}};
    control.insert[0].compatible=1;
    std::vector<Id> partner;
    const std::vector<int> core=size==16 ? std::vector<int>{3,5,7,11,19,23,37,43,59,71,97,113,181}
                                        : std::vector<int>{2,5,7,13,37,59,83,149};
    for (int i=0;i<baseline;++i)
        if (primes[i]!=233 && !std::binary_search(core.begin(),core.end(),primes[i])) partner.push_back(Id(i));
    Result planted;
    if (size==16) search(std::vector<Id>{id(3),id(5),id(7),id(11),id(19),id(23)},{control},16,planted,partner);
    else search(Four{id(2),id(5),id(7),id(13)},{control},11,planted,partner);
    if (int(partner.size())!=(size==16 ? 45 : 50) || planted.all!=1)
        throw std::runtime_error("planted high-tail split missing");
    i64 bases=0;
    for (const auto& g:groups) for (const auto& in:g.insert) bases+=in.compatible;
    if (bases!=(size==16 ? 782354 : 50108))
        throw std::runtime_error("high-tail base count disagrees with exact mass enumeration");
    std::vector<std::vector<Id>> prefixes;
    if (size==16) {
        for (unsigned mask=1;mask<(1u<<10);++mask) {
            std::vector<Id> fixed;
            int mass=0;
            for (int i=1;i<=10;++i) if (mask&(1u<<(i-1))) {fixed.push_back(Id(i)); mass+=weights[i];}
            int upper=mass+14;
            for (int i=11;i<11+14-int(fixed.size());++i) upper+=weights[i];
            if (1000LL*upper>=942LL*mass_scale && 1000LL*mass<=1060LL*mass_scale)
                prefixes.push_back(fixed);
        }
    } else {
        Id first=size%2 ? 0 : 1;
        int start=required_second ? id(required_second) : first+1, end_second=required_second ? start : 2;
        for (int second=start;second<=end_second;++second)
          for (int r=required_third ? id(required_third) : std::max(3,second+1);r+1<baseline;++r)
          for (int t=r+1;t<baseline;++t) {
            if (required_third && primes[r]!=required_third) continue;
            int upper=weights[first]+weights[second]+weights[r]+weights[t]+(size-6)*weights[t+1]+size-2;
            if (1000LL*upper>=951LL*mass_scale) prefixes.push_back({first,Id(second),Id(r),Id(t)});
        }
    }
    std::atomic<unsigned> next{0};
    std::array<Result,4> totals{};
    std::vector<std::thread> workers;
    for (int i=0;i<4;++i) workers.emplace_back([&,i]{
        for (;;) {
            unsigned n=next++;
            if (n>=prefixes.size()) break;
            search(prefixes[n],groups,size,totals[i]);
        }
    });
    for (auto& t:workers) t.join();
    Result total;
    for (auto r:totals) {
        total.tables+=r.tables; total.entries+=r.entries; total.lookups+=r.lookups; total.splits+=r.splits;
        total.fifth+=r.fifth; total.sixth+=r.sixth; total.all+=r.all;
    }
    std::cout<<"Bases "<<bases<<", nonempty prefixes "<<total.tables<<", subset entries "<<total.entries<<", lookups "<<total.lookups
             <<", compatible splits "<<total.splits<<", fifth row "<<total.fifth
             <<", sixth row "<<total.sixth<<", full congruences "<<total.all<<std::endl;
}
}
