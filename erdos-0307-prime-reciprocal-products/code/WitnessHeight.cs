// Enumerate squarefree unions near the smallest possible product at a fixed cardinality.
using System;
using System.Collections.Generic;
using System.Linq;
using System.Numerics;

class WitnessHeight
{
    const int MassScale = 1 << 27;
    const int LogScale = 128;

    struct Prime
    {
        public int Value, Mass, Log, Index;
        public ulong Signs;
    }

    struct Omission
    {
        public int Next;
        public ulong Mask, Signs;
    }

    readonly int size, minimum, bucketMask;
    readonly BigInteger height, baseline;
    readonly Prime[] low, high;
    readonly long[] massPrefix, logPrefix;
    readonly int massBudget, logBudget;
    readonly ulong baselineSigns;
    readonly int[] heads, indices;
    readonly uint[] possible;
    readonly int possibleMask;
    readonly List<Omission> omissions = new List<Omission>();
    public readonly List<BigInteger> Survivors = new List<BigInteger>();
    long highSets, baseMatches;

    static int[] Primes(int limit)
    {
        var composite = new bool[limit + 1];
        for (int p = 2; p <= limit / p; p++)
            if (!composite[p])
                for (int q = p * p; q <= limit; q += p)
                    composite[q] = true;
        return Enumerable.Range(2, limit - 1).Where(p => !composite[p]).ToArray();
    }

    // floor(128 log2(a/b)), computed entirely with integers for a >= b.
    static int LogCost(BigInteger a, BigInteger b)
    {
        BigInteger v = BigInteger.Pow(a, LogScale) / BigInteger.Pow(b, LogScale);
        byte[] bytes = v.ToByteArray();
        int i = bytes.Length - 1;
        while (bytes[i] == 0) i--;
        int bits = 8 * i;
        for (int top = bytes[i]; top > 1; top >>= 1) bits++;
        return bits;
    }

    public WitnessHeight(int size, int minimum, BigInteger height)
    {
        this.size = size;
        this.minimum = minimum;
        this.height = height;
        int[] initial = Primes(400).Take(size).ToArray();
        if (size > 63 || initial.Length != size) throw new ArgumentOutOfRangeException("size");
        int t = initial[size - 1];
        baseline = initial.Aggregate(BigInteger.One, (v, p) => v * p);
        BigInteger sum = initial.Aggregate(BigInteger.Zero, (v, p) => v + baseline / p);
        massBudget = (int)((sum - minimum * baseline) * MassScale / baseline);
        logBudget = LogCost(height, baseline);
        int upper = (int)(height / (baseline / t));
        int[] pool = Primes(upper);
        var squares = initial.Select(p => new bool[p]).ToArray();
        for (int i = 1; i < size; i++)
            for (int r = 1; r < initial[i]; r++)
                squares[i][r * r % initial[i]] = true;

        var entries = new Prime[pool.Length];
        for (int j = 0; j < pool.Length; j++)
        {
            int p = pool[j];
            ulong signs = 0;
            for (int i = 1; i < size; i++)
                if (p != initial[i] && !squares[i][p % initial[i]]) signs |= 1UL << i;
            entries[j] = new Prime {
                Value = p, Index = j, Signs = signs,
                Mass = (int)((long)MassScale * Math.Abs(t - p) / ((long)p * t)),
                Log = LogCost(Math.Max(p, t), Math.Min(p, t))
            };
            if (j < size) baselineSigns ^= signs;
        }
        low = entries.Take(size).Reverse().ToArray();
        high = entries.Skip(size).ToArray();
        massPrefix = new long[high.Length + 1];
        logPrefix = new long[high.Length + 1];
        for (int i = 0; i < high.Length; i++)
        {
            massPrefix[i + 1] = massPrefix[i] + high[i].Mass;
            logPrefix[i + 1] = logPrefix[i] + high[i].Log;
        }

        // Every row used in the table must belong to every admissible union.
        int forced = initial.TakeWhile(p => sum * pool[size] * p + baseline * p
                               - baseline * pool[size] <= minimum * baseline * pool[size] * p).Count();
        int bits = Math.Min(20, Math.Max(0, forced - 1));
        bucketMask = (1 << bits) - 1;
        heads = new int[bucketMask + 1];
        possibleMask = (1 << Math.Min(25, size-1)) - 1;
        possible = new uint[(possibleMask >> 5) + 1];
        indices = new int[size];
    }

    int Bucket(ulong signs) { return (int)(signs >> 1) & bucketMask; }

    void AddOmissions(int start, int left, int mass, int log, ulong mask, ulong signs)
    {
        if (left == 0)
        {
            int bucket = Bucket(signs);
            omissions.Add(new Omission { Next = heads[bucket], Mask = mask, Signs = signs });
            heads[bucket] = omissions.Count;
            // A removed row can have either sign. Mark every compatible 25-row signature.
            int free = (int)(mask >> 1) & possibleMask;
            for (int subset = free; ; subset = (subset-1) & free)
            {
                int key = ((int)(signs >> 1) ^ subset) & possibleMask;
                possible[key >> 5] |= 1U << (key & 31);
                if (subset == 0) break;
            }
            return;
        }
        for (int i = start; i + left <= low.Length; i++)
        {
            int leastMass = 0, leastLog = 0;
            for (int j = i; j < i + left; j++)
            {
                leastMass += low[j].Mass;
                leastLog += low[j].Log;
            }
            if (leastMass > mass || leastLog > log) break;
            Prime q = low[i];
            AddOmissions(i + 1, left - 1, mass - q.Mass, log - q.Log,
                         mask | (1UL << q.Index), signs ^ q.Signs);
        }
    }

    // Largest exclusive endpoint meeting both nondecreasing cost limits.
    int Last(int mass, int log)
    {
        int lo = 0, hi = high.Length;
        while (lo < hi)
        {
            int mid = lo + (hi - lo) / 2;
            if (high[mid].Mass <= mass && high[mid].Log <= log) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    void Insertions(int start, int left, int used, int mass, int log, ulong signs)
    {
        if (left == 1)
        {
            int stop = Last(mass, log);
            highSets += Math.Max(0, stop - start);
            for (int i = start; i < stop; i++)
            {
                ulong final = signs ^ high[i].Signs;
                int key = (int)(final >> 1) & possibleMask;
                if ((possible[key >> 5] & (1U << (key & 31))) == 0) continue;
                for (int j = heads[Bucket(final)]; j != 0; j = omissions[j - 1].Next)
                {
                    Omission a = omissions[j - 1];
                    if (((a.Signs ^ final) & ~a.Mask) != 0) continue;
                    indices[used] = i;
                    Inspect(a.Mask, used + 1);
                }
            }
            return;
        }
        for (int i = start; i + left <= high.Length; i++)
        {
            if (massPrefix[i + left] - massPrefix[i] > mass ||
                logPrefix[i + left] - logPrefix[i] > log) break;
            indices[used] = i;
            Insertions(i + 1, left - 1, used + 1, mass - high[i].Mass,
                       log - high[i].Log, signs ^ high[i].Signs);
        }
    }

    void Inspect(ulong omitted, int added)
    {
        baseMatches++;
        var union = low.Where(p => (omitted & (1UL << p.Index)) == 0).Select(p => p.Value)
                       .Concat(indices.Take(added).Select(i => high[i].Value)).ToArray();
        BigInteger product = union.Aggregate(BigInteger.One, (v, p) => v * p);
        if (size >= 61)
            Console.WriteLine("Base rows pass for omissions {" +
                String.Join(",", low.Where(p => (omitted & (1UL << p.Index)) != 0).Select(p => p.Value)) +
                "}, insertions {" + String.Join(",", indices.Take(added).Select(i => high[i].Value)) + "}.");
        if (product > height) return;
        BigInteger derivative = union.Aggregate(BigInteger.Zero, (v, p) => v + product / p);
        if (derivative <= minimum * product) return;
        foreach (int p in union)
            if (p != 2 && BigInteger.ModPow(product / p, (p - 1) / 2, p) != 1) return;
        Survivors.Add(product);
    }

    public void Run(bool report)
    {
        if (baselineSigns == 0) Inspect(0, 0);
        for (int j = 1; j <= size && j <= high.Length; j++)
        {
            int aMass = low.Take(j).Sum(p => p.Mass), aLog = low.Take(j).Sum(p => p.Log);
            if (aMass + massPrefix[j] > massBudget || aLog + logPrefix[j] > logBudget) break;
            Array.Clear(heads, 0, heads.Length);
            Array.Clear(possible, 0, possible.Length);
            omissions.Clear();
            AddOmissions(0, j, massBudget - (int)massPrefix[j], logBudget - (int)logPrefix[j],
                         0, baselineSigns);
            highSets = baseMatches = 0;
            Insertions(0, j, 0, massBudget - aMass, logBudget - aLog, 0);
            if (report) Console.WriteLine("{0} swaps, {1:N0} omission sets, {2:N0} insertion sets, {3:N0} base-row matches.",
                                           j, omissions.Count, highSets, baseMatches);
        }
    }

    static void Main()
    {
        var small = new WitnessHeight(4, 1, 1200);
        small.Run(false);
        if (!small.Survivors.OrderBy(n => n).SequenceEqual(new BigInteger[] { 570, 714, 858 }))
            throw new Exception("Small square-row control failed.");
        BigInteger m = BigInteger.Pow(10, 61);
        int[] first = Primes(307);
        if (first.Length != 63) throw new Exception("Expected 63 primes through 307.");
        BigInteger product = BigInteger.One, derivative = BigInteger.Zero;
        for (int i = 0; i < first.Length; i++)
        {
            derivative = first[i]*derivative + product;
            product *= first[i];
            if ((i == 60 && 90*derivative >= 181*product) ||
                (i == 61 && 72*derivative >= 145*product))
                throw new Exception("Member ratio bound failed.");
        }
        if (product*product <= m*m*derivative)
            throw new Exception("The 63-prime primorial bound failed.");
        foreach (int size in new int[] { 61, 62 })
        {
            Console.WriteLine("Testing " + size + " primes.");
            var search = new WitnessHeight(size, 2, size == 61 ? 10*m*m/9 : 9*m*m/8);
            search.Run(true);
            if (search.Survivors.Count != 0)
                throw new Exception("Inspect union products " + String.Join(", ", search.Survivors));
        }
    }
}
