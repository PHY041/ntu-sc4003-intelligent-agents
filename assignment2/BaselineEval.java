import java.util.*;

/**
 * Focused evaluation of student_Player against the 6 instructor-provided
 * baselines. Produces:
 *   1. Tournament table with my player + 6 baselines (500 iterations)
 *   2. Head-to-head matrix: my player's avg score-per-round when paired with
 *      every (B, C) combination of baselines
 *   3. Pairwise w/l record: does my player beat each baseline head-to-head?
 */
public class BaselineEval {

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

    class NicePlayer extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) { return 0; }
    }
    class NastyPlayer extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) { return 1; }
    }
    class RandomPlayer extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            return Math.random() < 0.5 ? 0 : 1;
        }
    }
    class TolerantPlayer extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            int coop = 0, def = 0;
            for (int i = 0; i < n; i++) {
                if (o1[i] == 0) coop++; else def++;
                if (o2[i] == 0) coop++; else def++;
            }
            return def > coop ? 1 : 0;
        }
    }
    class FreakyPlayer extends Player {
        int action;
        FreakyPlayer() { action = Math.random() < 0.5 ? 0 : 1; }
        int selectAction(int n, int[] mh, int[] o1, int[] o2) { return action; }
    }
    class T4TPlayer extends Player {
        int selectAction(int n, int[] mh, int[] o1, int[] o2) {
            if (n == 0) return 0;
            return Math.random() < 0.5 ? o1[n - 1] : o2[n - 1];
        }
    }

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

    int totalPlayers = 7;
    String[] names = {"Nice", "Nasty", "Random", "Tolerant", "Freaky", "T4T", "student"};
    Player makePlayer(int which) {
        switch (which) {
            case 0: return new NicePlayer();
            case 1: return new NastyPlayer();
            case 2: return new RandomPlayer();
            case 3: return new TolerantPlayer();
            case 4: return new FreakyPlayer();
            case 5: return new T4TPlayer();
            case 6: return new student_Player();
        }
        throw new RuntimeException("Bad index");
    }

    public static void main(String[] args) {
        BaselineEval e = new BaselineEval();
        int iters = args.length > 0 ? Integer.parseInt(args[0]) : 500;
        e.run(iters);
    }

    void run(int iterations) {
        int N = totalPlayers;
        int MY = 6;
        double[] total = new double[N];
        double[] sq = new double[N];
        int[] wins1st = new int[N];

        // Head-to-head: my player with (B, C) baselines
        double[][] h2hPerRound = new double[N][N];
        int[][] h2hCount = new int[N][N];

        // Pairwise w/l when I share a match with baseline B (average my score vs B's)
        double[] myScoreVs = new double[N];
        double[] oppScoreVs = new double[N];
        int[] matchesVs = new int[N];

        double[][] perIter = new double[iterations][N];

        for (int it = 0; it < iterations; it++) {
            double[] iterScore = new double[N];
            for (int i = 0; i < N; i++) {
                for (int j = i; j < N; j++) {
                    for (int k = j; k < N; k++) {
                        Player A = makePlayer(i);
                        Player B = makePlayer(j);
                        Player C = makePlayer(k);
                        int rounds = 90 + (int) Math.rint(20 * Math.random());
                        float[] r = scoresOfMatch(A, B, C, rounds);
                        iterScore[i] += r[0];
                        iterScore[j] += r[1];
                        iterScore[k] += r[2];

                        // If my player is in this match, record H2H per-round
                        int[] ids = {i, j, k};
                        float[] scores = {r[0], r[1], r[2]};
                        int myPos = -1;
                        for (int p = 0; p < 3; p++) if (ids[p] == MY) { myPos = p; break; }
                        if (myPos >= 0) {
                            int b1 = ids[(myPos + 1) % 3], b2 = ids[(myPos + 2) % 3];
                            h2hPerRound[b1][b2] += scores[myPos];
                            h2hCount[b1][b2]++;
                            if (b1 != b2) {
                                h2hPerRound[b2][b1] += scores[myPos];
                                h2hCount[b2][b1]++;
                            }

                            // Pairwise: count my score vs each opponent's score
                            for (int p = 0; p < 3; p++) {
                                if (p == myPos) continue;
                                myScoreVs[ids[p]] += scores[myPos];
                                oppScoreVs[ids[p]] += scores[p];
                                matchesVs[ids[p]]++;
                            }
                        }
                    }
                }
            }
            for (int p = 0; p < N; p++) {
                total[p] += iterScore[p];
                sq[p] += iterScore[p] * iterScore[p];
                perIter[it][p] = iterScore[p];
            }
            Integer[] ranked = new Integer[N];
            for (int i = 0; i < N; i++) ranked[i] = i;
            final int f = it;
            Arrays.sort(ranked, (a, b) -> Double.compare(perIter[f][b], perIter[f][a]));
            wins1st[ranked[0]]++;
        }

        // ---- Overall table ----
        double[] means = new double[N], stds = new double[N];
        for (int p = 0; p < N; p++) {
            means[p] = total[p] / iterations;
            double v = sq[p] / iterations - means[p] * means[p];
            stds[p] = Math.sqrt(Math.max(0, v));
        }
        Integer[] sorted = new Integer[N];
        for (int i = 0; i < N; i++) sorted[i] = i;
        final double[] mf = means;
        Arrays.sort(sorted, (a, b) -> Double.compare(mf[b], mf[a]));

        System.out.println();
        System.out.println("========== Baseline Tournament (" + iterations + " iterations) ==========");
        System.out.printf("%-4s %-20s %10s %10s %10s%n", "Rank", "Player", "Mean", "Std", "1st%");
        System.out.println("-------------------------------------------------------------");
        for (int r = 0; r < N; r++) {
            int p = sorted[r];
            System.out.printf("%-4d %-20s %10.2f %10.2f %9.1f%%%n",
                    r + 1, names[p], means[p], stds[p],
                    100.0 * wins1st[p] / iterations);
        }

        // ---- Head-to-head matrix: my avg score-per-round when partners are (B, C) ----
        System.out.println();
        System.out.println("========== Head-to-Head: student's avg score/round by partner pair ==========");
        System.out.printf("%-12s", "partners ↓→");
        for (int j = 0; j < N - 1; j++) System.out.printf(" %9s", names[j]);
        System.out.println();
        for (int i = 0; i < N - 1; i++) {
            System.out.printf("%-12s", names[i]);
            for (int j = 0; j < N - 1; j++) {
                if (h2hCount[i][j] == 0) { System.out.printf(" %9s", "-"); continue; }
                System.out.printf(" %9.2f", h2hPerRound[i][j] / h2hCount[i][j]);
            }
            System.out.println();
        }

        // ---- Pairwise: head-to-head summary vs each baseline ----
        System.out.println();
        System.out.println("========== Pairwise record: student vs baseline ==========");
        System.out.printf("%-12s %12s %12s %8s%n", "Opponent", "My avg/r", "Opp avg/r", "Margin");
        System.out.println("-----------------------------------------------------");
        for (int p = 0; p < N - 1; p++) {
            if (matchesVs[p] == 0) continue;
            double my = myScoreVs[p] / matchesVs[p];
            double opp = oppScoreVs[p] / matchesVs[p];
            System.out.printf("%-12s %12.3f %12.3f %+7.3f%n", names[p], my, opp, my - opp);
        }
        System.out.println();
    }
}
