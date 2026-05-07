// SC4003 Assignment 2 — Three-Player Iterated Prisoner's Dilemma
// Author: Student (Matric: )
//
// Strategy: "Lean Tolerant Tit-for-Tat"
// ----------------------------------------------------------------------------
// Design rationale (payoff analysis):
//   U(DCC)=8 > U(CCC)=6 > U(DDC)=5 > U(CDC)=3 > U(DDD)=2 > U(CDD)=0
//
// Over a 100-round match, the mutual-cooperation state (CCC = 6/round) beats
// the mutual-defection state (DDD = 2/round) by 400 points. The strategy is
// therefore engineered to LOCK the CCC equilibrium against cooperative or
// reactive opponents, while refusing to be exploited by persistent defectors.
//
// Decision rules (applied in order):
//   R0. Round 0:  Cooperate (minimal trust signal).
//   R1. coopRate < 30%: Defect  — both opponents are clearly hostile.
//   R2. Both opponents cooperated last round: Cooperate — sustain CCC.
//       Resisting the +2/round temptation of DCC=8 is critical: unilateral
//       defection is punished by T4T/Tolerant clusters for many rounds.
//   R3. Both opponents defected last round: Defect — stay in mutual-defection
//       regime (CDD=0 is strictly worse than DDD=2).
//   R4. Mixed signal (one C, one D): Tolerant TfT — cooperate iff the overall
//       coopRate across both opponents' full history is >= 50%. This forgives
//       stochastic/noisy defections (e.g. RandomPlayer, drunken T4T) while
//       punishing sustained exploitation.
//
// Design decisions justified by ablation (see report, Table 2):
//   - No initial 2-round cooperation signal  (+5.0 pts vs "signal" variant)
//   - No DDD recovery probe                  (+0.8 pts vs "recovery" variant)
//   - No end-game defection                  (match length unknown; penalised
//                                             by Tolerant cluster meta)
//   - No exploitation of NicePlayer          (indistinguishable from betrayal
//                                             from a T4T's perspective; triggers
//                                             retaliation cascade)

class student_Player extends Player {

    int selectAction(int n, int[] myHistory, int[] oppHistory1, int[] oppHistory2) {
        // R0. First round — cooperate (cheap trust signal)
        if (n == 0) return 0;

        int lastOpp1 = oppHistory1[n - 1];
        int lastOpp2 = oppHistory2[n - 1];

        // Combined cooperation rate across both opponents' full history
        int totalCoop = 0;
        for (int i = 0; i < n; i++) {
            if (oppHistory1[i] == 0) totalCoop++;
            if (oppHistory2[i] == 0) totalCoop++;
        }
        double coopRate = (double) totalCoop / (2.0 * n);

        // R1. Persistent hostile opponents — defect
        if (coopRate < 0.3) return 1;

        // R2. Both cooperated last round — sustain CCC equilibrium
        if (lastOpp1 == 0 && lastOpp2 == 0) return 0;

        // R3. Both defected last round — stay in mutual defection
        if (lastOpp1 == 1 && lastOpp2 == 1) return 1;

        // R4. Mixed signal — tolerant TfT on overall cooperation rate
        return coopRate >= 0.5 ? 0 : 1;
    }
}
