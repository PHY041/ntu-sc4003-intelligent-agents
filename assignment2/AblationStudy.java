import java.util.*;

/**
 * Ablation study: student_Player vs systematically modified variants,
 * all run against the 6 instructor baselines. 1000 iterations for stability.
 *
 * Variants:
 *   A. student (full, final)           — Lean Tolerant TfT (submitted)
 *   B. +initial signal (first 2 rounds C)   — tests whether signalling helps
 *   C. +DDD recovery probe                  — tests whether recovery helps
 *   D. strict reciprocator (no tolerance)   — tests whether 50% tolerance helps
 *   E. threshold 0.4 (more defective)       — tests threshold sensitivity
 *   F. per-opponent rate                    — tests per-opp vs combined rate
 */
public class AblationStudy {

    static int[][][] payoff = {
        {{6, 3}, {3, 0}},
        {{8, 5}, {5, 2}}
    };

    abstract class Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) { throw new RuntimeException(); }
        final String name() {
            String s = getClass().getName();
            return s.substring(s.indexOf('$') + 1);
        }
    }

    class NicePlayer extends Player { int selectAction(int n, int[] m, int[] o1, int[] o2) { return 0; } }
    class NastyPlayer extends Player { int selectAction(int n, int[] m, int[] o1, int[] o2) { return 1; } }
    class RandomPlayer extends Player { int selectAction(int n, int[] m, int[] o1, int[] o2) { return Math.random() < 0.5 ? 0 : 1; } }
    class TolerantPlayer extends Player {
        int selectAction(int n, int[] m, int[] o1, int[] o2) {
            int c = 0, d = 0;
            for (int i = 0; i < n; i++) {
                if (o1[i] == 0) c++; else d++;
                if (o2[i] == 0) c++; else d++;
            }
            return d > c ? 1 : 0;
        }
    }
    class FreakyPlayer extends Player {
        int a; FreakyPlayer() { a = Math.random() < 0.5 ? 0 : 1; }
        int selectAction(int n, int[] m, int[] o1, int[] o2) { return a; }
    }
    class T4TPlayer extends Player {
        int selectAction(int n, int[] m, int[] o1, int[] o2) {
            if (n == 0) return 0;
            return Math.random() < 0.5 ? o1[n - 1] : o2[n - 1];
        }
    }

    // A. Final submission
    class A_student extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            int lo1 = o1[n - 1], lo2 = o2[n - 1];
            int c = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c++; if (o2[i] == 0) c++; }
            double r = (double) c / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.5 ? 0 : 1;
        }
    }

    // B. +2-round initial signal
    class B_addSignal extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n < 2) return 0;
            int lo1 = o1[n - 1], lo2 = o2[n - 1];
            int c = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c++; if (o2[i] == 0) c++; }
            double r = (double) c / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.5 ? 0 : 1;
        }
    }

    // C. +DDD recovery probe
    class C_addRecovery extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            int lo1 = o1[n - 1], lo2 = o2[n - 1];
            int c = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c++; if (o2[i] == 0) c++; }
            double r = (double) c / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) {
                if (n >= 3 && mh[n - 1] == 1 && mh[n - 2] == 1
                        && o1[n - 2] == 1 && o2[n - 2] == 1 && r > 0.3) return 0;
                return 1;
            }
            return r >= 0.5 ? 0 : 1;
        }
    }

    // D. Strict reciprocator (no tolerance — only cooperate if both coop last round)
    class D_strictReciprocator extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            return (o1[n - 1] == 0 && o2[n - 1] == 0) ? 0 : 1;
        }
    }

    // E. Threshold lowered to 0.4 (more defective)
    class E_threshold04 extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            int lo1 = o1[n - 1], lo2 = o2[n - 1];
            int c = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c++; if (o2[i] == 0) c++; }
            double r = (double) c / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.4 ? 0 : 1;
        }
    }

    // F. Per-opponent rate (both opps must be cooperative)
    class F_perOpponent extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            int c1 = 0, c2 = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c1++; if (o2[i] == 0) c2++; }
            double r1 = (double) c1 / n, r2 = (double) c2 / n;
            if (r1 < 0.5 || r2 < 0.5) return 1;
            return 0;
        }
    }

    // G. Combined: Lean + per-opp Nice+Nasty exploitation
    class G_combined extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            int c1 = 0, c2 = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c1++; if (o2[i] == 0) c2++; }
            double r1 = (double) c1 / n, r2 = (double) c2 / n;
            double r = (r1 + r2) / 2;
            int lo1 = o1[n - 1], lo2 = o2[n - 1];
            // Nice+Nasty exploitation: one opp pure coop, one pure def → defect to harvest
            if (n >= 3 && ((r1 > 0.9 && r2 < 0.1) || (r1 < 0.1 && r2 > 0.9))) return 1;
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.5 ? 0 : 1;
        }
    }

    // H. Per-opp with a tolerance buffer — cooperate if BOTH opps have >= 0.5 rate AND
    //    at least one cooperated last round (avoids spiral on stochastic defection)
    class H_perOppBuffered extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            int c1 = 0, c2 = 0;
            for (int i = 0; i < n; i++) { if (o1[i] == 0) c1++; if (o2[i] == 0) c2++; }
            double r1 = (double) c1 / n, r2 = (double) c2 / n;
            int lo1 = o1[n - 1], lo2 = o2[n - 1];
            // Either opp is hostile → defect
            if (r1 < 0.5 || r2 < 0.5) return 1;
            // Both cooperative historically, both coop last round → CCC
            if (lo1 == 0 && lo2 == 0) return 0;
            // Both cooperative historically, but mixed last round — forgive (tolerant)
            return 0;
        }
    }

    float[] scoresOfMatch(Player A, Player B, Player C, int rounds) {
        int[] HA = new int[0], HB = new int[0], HC = new int[0];
        float sA = 0, sB = 0, sC = 0;
        for (int i = 0; i < rounds; i++) {
            int pA = A.selectAction(i, HA, HB, HC);
            int pB = B.selectAction(i, HB, HC, HA);
            int pC = C.selectAction(i, HC, HA, HB);
            sA += payoff[pA][pB][pC];
            sB += payoff[pB][pC][pA];
            sC += payoff[pC][pA][pB];
            HA = ext(HA, pA); HB = ext(HB, pB); HC = ext(HC, pC);
        }
        return new float[]{sA / rounds, sB / rounds, sC / rounds};
    }

    int[] ext(int[] arr, int next) {
        int[] r = new int[arr.length + 1];
        System.arraycopy(arr, 0, r, 0, arr.length);
        r[r.length - 1] = next;
        return r;
    }

    // Evaluate one candidate strategy against the 6 baselines.
    // Returns mean tournament score over the given number of iterations.
    double evaluateCandidate(Player candidate, String candName, int iterations) {
        // 7 players: 6 baselines + candidate
        double total = 0, sumSq = 0;
        int[] firstCount = new int[7];
        double[][] perIter = new double[iterations][7];

        for (int it = 0; it < iterations; it++) {
            double[] scores = new double[7];
            Player[] pool = {
                new NicePlayer(), new NastyPlayer(), new RandomPlayer(),
                new TolerantPlayer(), new FreakyPlayer(), new T4TPlayer(),
                candidate  // reused across triples in a single iteration, matches original behaviour
            };
            // Rebuild candidate per match to reset any state
            for (int i = 0; i < 7; i++) {
                for (int j = i; j < 7; j++) {
                    for (int k = j; k < 7; k++) {
                        Player A = buildPlayer(i, candidate.getClass());
                        Player B = buildPlayer(j, candidate.getClass());
                        Player C = buildPlayer(k, candidate.getClass());
                        int rounds = 90 + (int) Math.rint(20 * Math.random());
                        float[] r = scoresOfMatch(A, B, C, rounds);
                        scores[i] += r[0];
                        scores[j] += r[1];
                        scores[k] += r[2];
                    }
                }
            }
            total += scores[6];
            sumSq += scores[6] * scores[6];
            perIter[it][6] = scores[6];
            for (int p = 0; p < 7; p++) perIter[it][p] = scores[p];
            Integer[] ranked = new Integer[7];
            for (int i = 0; i < 7; i++) ranked[i] = i;
            final int f = it;
            Arrays.sort(ranked, (a, b) -> Double.compare(perIter[f][b], perIter[f][a]));
            firstCount[ranked[0]]++;
        }
        double mean = total / iterations;
        double var = sumSq / iterations - mean * mean;
        double std = Math.sqrt(Math.max(0, var));
        double firstPct = 100.0 * firstCount[6] / iterations;
        System.out.printf("%-22s mean=%8.3f  std=%6.3f  1st=%5.1f%%%n",
                candName, mean, std, firstPct);
        return mean;
    }

    Player buildPlayer(int idx, Class<?> candClass) {
        switch (idx) {
            case 0: return new NicePlayer();
            case 1: return new NastyPlayer();
            case 2: return new RandomPlayer();
            case 3: return new TolerantPlayer();
            case 4: return new FreakyPlayer();
            case 5: return new T4TPlayer();
            case 6:
                try { return (Player) candClass.getDeclaredConstructor(getClass()).newInstance(this); }
                catch (Exception e) { throw new RuntimeException(e); }
        }
        throw new RuntimeException();
    }

    public static void main(String[] args) {
        AblationStudy s = new AblationStudy();
        int iters = args.length > 0 ? Integer.parseInt(args[0]) : 1000;

        System.out.println("Ablation study — " + iters + " iterations per candidate");
        System.out.println("Opponents: Nice, Nasty, Random, Tolerant, Freaky, T4T");
        System.out.println("---------------------------------------------------------------");

        double base = s.evaluateCandidate(s.new A_student(),       "A. student (sub)", iters);
        System.out.println();
        System.out.println("  ablations (delta vs A):");
        double b = s.evaluateCandidate(s.new B_addSignal(),             "B. +signal(2 rounds C)", iters);
        System.out.printf("    Δ = %+.3f%n", b - base);
        double c = s.evaluateCandidate(s.new C_addRecovery(),           "C. +DDD recovery probe", iters);
        System.out.printf("    Δ = %+.3f%n", c - base);
        double d = s.evaluateCandidate(s.new D_strictReciprocator(),    "D. strict reciprocator", iters);
        System.out.printf("    Δ = %+.3f%n", d - base);
        double e = s.evaluateCandidate(s.new E_threshold04(),           "E. threshold 0.4",        iters);
        System.out.printf("    Δ = %+.3f%n", e - base);
        double f = s.evaluateCandidate(s.new F_perOpponent(),           "F. per-opp rate",         iters);
        System.out.printf("    Δ = %+.3f%n", f - base);
        double g = s.evaluateCandidate(s.new G_combined(),              "G. Lean + NN-exploit",    iters);
        System.out.printf("    Δ = %+.3f%n", g - base);
        double h = s.evaluateCandidate(s.new H_perOppBuffered(),        "H. per-opp buffered",     iters);
        System.out.printf("    Δ = %+.3f%n", h - base);

        System.out.println();
        System.out.println("Interpretation: negative Δ = ablation hurts (the removed/changed rule helped).");
    }
}
