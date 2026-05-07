import java.util.*;

/**
 * Local evaluation harness for SC4003 Assignment 2.
 *
 * v2: systematic variant exploration after initial run showed the "full"
 * design (signal + tolerance + recovery) under-performed simpler variants.
 *
 * This run evaluates 7 strategy variants (5 of them named Variant_*) against
 * the 6 instructor baselines + 5 meta-opponents, over 300 iterations, to
 * select the single best strategy for submission as student_Player.
 */
public class TournamentHarness {

    static int[][][] payoff = {
        {{6, 3}, {3, 0}},
        {{8, 5}, {5, 2}}
    };

    abstract class Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            throw new RuntimeException("Override me");
        }
        final String name() {
            String result = getClass().getName();
            return result.substring(result.indexOf('$') + 1);
        }
    }

    // ---------- Instructor-provided baselines ----------

    class NicePlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            return 0;
        }
    }
    class NastyPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            return 1;
        }
    }
    class RandomPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            return Math.random() < 0.5 ? 0 : 1;
        }
    }
    class TolerantPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            int coop = 0, def = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++; else def++;
                if (oppHistory2[i] == 0) coop++; else def++;
            }
            return def > coop ? 1 : 0;
        }
    }
    class FreakyPlayer extends Player {
        int action;
        FreakyPlayer() { action = Math.random() < 0.5 ? 0 : 1; }
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            return action;
        }
    }
    class T4TPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            return Math.random() < 0.5 ? oppHistory1[n - 1] : oppHistory2[n - 1];
        }
    }

    // ---------- Meta-opponents (likely student submissions) ----------

    class GrimTriggerPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 1 || oppHistory2[i] == 1) return 1;
            }
            return 0;
        }
    }
    class PavlovPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lastPayoff = payoff[myHistory[n - 1]][oppHistory1[n - 1]][oppHistory2[n - 1]];
            int last = myHistory[n - 1];
            return lastPayoff >= 5 ? last : 1 - last;
        }
    }
    class GenerousTfTPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int mirror = Math.random() < 0.5 ? oppHistory1[n - 1] : oppHistory2[n - 1];
            if (mirror == 1 && Math.random() < 0.1) return 0;
            return mirror;
        }
    }
    class ProberPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 1;
            if (n == 1 || n == 2) return 0;
            if (oppHistory1[1] == 0 && oppHistory2[1] == 0
                    && oppHistory1[2] == 0 && oppHistory2[2] == 0) {
                return 1;
            }
            int defCount = oppHistory1[n - 1] + oppHistory2[n - 1];
            return defCount >= 1 ? 1 : 0;
        }
    }
    class SuspiciousTfTPlayer extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 1;
            return Math.random() < 0.5 ? oppHistory1[n - 1] : oppHistory2[n - 1];
        }
    }

    // ---------- Candidate strategies for submission ----------

    // v_full: original design — signal(2) + tolerance + DDD recovery
    class Variant_Full extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n < 2) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) {
                if (n >= 3 && myHistory[n - 1] == 1 && myHistory[n - 2] == 1
                        && oppHistory1[n - 2] == 1 && oppHistory2[n - 2] == 1 && r > 0.3)
                    return 0;
                return 1;
            }
            return r >= 0.5 ? 0 : 1;
        }
    }

    // v_noSignal: start applying rules immediately from round 1 (only round 0 is C)
    class Variant_NoSignal extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) {
                if (n >= 3 && myHistory[n - 1] == 1 && myHistory[n - 2] == 1
                        && oppHistory1[n - 2] == 1 && oppHistory2[n - 2] == 1 && r > 0.3)
                    return 0;
                return 1;
            }
            return r >= 0.5 ? 0 : 1;
        }
    }

    // v_lean: no signal, no recovery — simplest tolerant-TfT
    class Variant_Lean extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.5 ? 0 : 1;
        }
    }

    // v_aggressive: more willing to defect (threshold 0.4 instead of 0.5)
    class Variant_Aggressive extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.4 ? 0 : 1;
        }
    }

    // v_strict: reciprocator — only cooperate if BOTH opponents cooperated last round
    class Variant_Strict extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            return (oppHistory1[n - 1] == 0 && oppHistory2[n - 1] == 0) ? 0 : 1;
        }
    }

    // v_window: tolerant but uses last-20-round window instead of full history
    class Variant_Window extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int start = Math.max(0, n - 20);
            int coop = 0, total = 0;
            for (int i = start; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
                total += 2;
            }
            double r = (double) coop / total;
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.5 ? 0 : 1;
        }
    }

    // v_strict05: v_Lean but tolerance is STRICT > 0.5 (coopRate=0.5 → defect)
    class Variant_Strict05 extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r > 0.5 ? 0 : 1; // strict
        }
    }

    // v_perOpp: per-opponent rate — both must be cooperative for me to cooperate
    class Variant_PerOpp extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int c1 = 0, c2 = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) c1++;
                if (oppHistory2[i] == 0) c2++;
            }
            double r1 = (double) c1 / n, r2 = (double) c2 / n;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            // One opponent is mostly hostile → defect (captures Nice+Nasty case)
            if (r1 < 0.5 || r2 < 0.5) return 1;
            // Both cooperative AND both coop last round → sustain CCC
            if (lo1 == 0 && lo2 == 0) return 0;
            // Both cooperative historically but one defected last round → forgive
            return 0;
        }
    }

    // v_hybrid: v_Lean + exploit-detection (start D only against confirmed pure defectors)
    class Variant_Hybrid extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            // Hard defect against persistent hostiles
            if (r < 0.25) return 1;
            // Lock CCC if both coop last round
            if (lo1 == 0 && lo2 == 0) return 0;
            // Both defected last — mirror unless mostly-cooperative history
            if (lo1 == 1 && lo2 == 1) {
                if (r > 0.6 && n >= 4) return 0; // probe only if history strongly cooperative
                return 1;
            }
            // Mixed signal — tolerant
            return r >= 0.5 ? 0 : 1;
        }
    }

    // ---------- Main submission ----------
    // Final: Lean Tolerant Tit-for-Tat (data-selected after full variant sweep).
    // Rank #1 in 300-iter 21-player tournament; rank #1 in 1000-iter 6-baseline
    // evaluation. More aggressive variants (NN-exploit, per-opp) traded 21-player
    // robustness for baseline gains — rejected after validation.
    class student_Player extends Player {
        int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
            if (n == 0) return 0;
            int lo1 = oppHistory1[n - 1], lo2 = oppHistory2[n - 1];
            int coop = 0;
            for (int i = 0; i < n; i++) {
                if (oppHistory1[i] == 0) coop++;
                if (oppHistory2[i] == 0) coop++;
            }
            double r = (double) coop / (2.0 * n);
            if (r < 0.3) return 1;
            if (lo1 == 0 && lo2 == 0) return 0;
            if (lo1 == 1 && lo2 == 1) return 1;
            return r >= 0.5 ? 0 : 1;
        }
    }

    // ---------- Tournament mechanics ----------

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

    int totalPlayers = 21;

    Player makePlayer(int which) {
        switch (which) {
            case 0:  return new NicePlayer();
            case 1:  return new NastyPlayer();
            case 2:  return new RandomPlayer();
            case 3:  return new TolerantPlayer();
            case 4:  return new FreakyPlayer();
            case 5:  return new T4TPlayer();
            case 6:  return new GrimTriggerPlayer();
            case 7:  return new PavlovPlayer();
            case 8:  return new GenerousTfTPlayer();
            case 9:  return new ProberPlayer();
            case 10: return new SuspiciousTfTPlayer();
            case 11: return new student_Player();
            case 12: return new Variant_Full();
            case 13: return new Variant_NoSignal();
            case 14: return new Variant_Lean();
            case 15: return new Variant_Aggressive();
            case 16: return new Variant_Strict();
            case 17: return new Variant_Window();
            case 18: return new Variant_Hybrid();
            case 19: return new Variant_Strict05();
            case 20: return new Variant_PerOpp();
        }
        throw new RuntimeException("Bad player index");
    }

    public static void main(String[] args) {
        TournamentHarness harness = new TournamentHarness();
        int iterations = args.length > 0 ? Integer.parseInt(args[0]) : 300;
        harness.runRepeatedTournament(iterations);
    }

    void runRepeatedTournament(int iterations) {
        double[] totalScore = new double[totalPlayers];
        double[] sumSquares = new double[totalPlayers];
        double[][] perIter = new double[iterations][totalPlayers];
        long start = System.currentTimeMillis();

        for (int iter = 0; iter < iterations; iter++) {
            double[] iterScore = new double[totalPlayers];
            for (int i = 0; i < totalPlayers; i++) {
                for (int j = i; j < totalPlayers; j++) {
                    for (int k = j; k < totalPlayers; k++) {
                        Player A = makePlayer(i);
                        Player B = makePlayer(j);
                        Player C = makePlayer(k);
                        int rounds = 90 + (int) Math.rint(20 * Math.random());
                        float[] r = scoresOfMatch(A, B, C, rounds);
                        iterScore[i] += r[0];
                        iterScore[j] += r[1];
                        iterScore[k] += r[2];
                    }
                }
            }
            for (int p = 0; p < totalPlayers; p++) {
                totalScore[p] += iterScore[p];
                sumSquares[p] += iterScore[p] * iterScore[p];
                perIter[iter][p] = iterScore[p];
            }
            if (iter % 30 == 29) System.out.println("  iter " + (iter + 1) + "/" + iterations);
        }
        long elapsed = System.currentTimeMillis() - start;

        double[] means = new double[totalPlayers], stds = new double[totalPlayers];
        for (int p = 0; p < totalPlayers; p++) {
            means[p] = totalScore[p] / iterations;
            double var = sumSquares[p] / iterations - means[p] * means[p];
            stds[p] = Math.sqrt(Math.max(0, var));
        }

        int[] firstCount = new int[totalPlayers];
        int[] top3Count = new int[totalPlayers];
        for (int iter = 0; iter < iterations; iter++) {
            Integer[] ranked = new Integer[totalPlayers];
            for (int i = 0; i < totalPlayers; i++) ranked[i] = i;
            final int f = iter;
            Arrays.sort(ranked, (a, b) -> Double.compare(perIter[f][b], perIter[f][a]));
            firstCount[ranked[0]]++;
            for (int r = 0; r < 3; r++) top3Count[ranked[r]]++;
        }

        Integer[] sorted = new Integer[totalPlayers];
        for (int i = 0; i < totalPlayers; i++) sorted[i] = i;
        final double[] m = means;
        Arrays.sort(sorted, (a, b) -> Double.compare(m[b], m[a]));

        System.out.println();
        System.out.println("========================================================");
        System.out.println("  Tournament Results (" + iterations + " iterations, "
                + (elapsed / 1000.0) + "s)");
        System.out.println("========================================================");
        System.out.printf("%-4s %-30s %10s %10s %10s %10s%n",
                "Rank", "Player", "Mean", "Std", "1st %", "Top3 %");
        System.out.println("--------------------------------------------------------------------------------");
        for (int rank = 0; rank < totalPlayers; rank++) {
            int p = sorted[rank];
            System.out.printf("%-4d %-30s %10.2f %10.2f %9.1f%% %9.1f%%%n",
                    rank + 1, makePlayer(p).name(),
                    means[p], stds[p],
                    100.0 * firstCount[p] / iterations,
                    100.0 * top3Count[p] / iterations);
        }
        System.out.println();
    }
}
