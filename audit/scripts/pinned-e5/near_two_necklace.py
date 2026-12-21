"""near_two_necklace.py -- single-pivot configurations with radius classes of sizes N and N-1 / N-2.
Uses the functions of two_necklace4.py (free tangent angles, pure-float Levenberg-Marquardt).
Inverted picture, pivot = origin: N tangent lines of the unit circle, p_i = L_i ^ L_{i+1} (first class, size N);
second class: the chords p_a p_b along the step-2 cycle with `drop` chords removed, all at equal distance from O.
`drop` tangent angles are prescribed (asymmetric perturbation of the regular N-gon) and the others solved for.
drop=1 : solutions found are mirror-symmetric (isosceles trapezoids => four concyclic points, NOT general position)
drop=2 : general position (numerically), classes [N, N-2]  =>  E(x) = N^2+(N-2)^2+ (C(N,2)-2N+2) ~ 2.5 N^2.
Output of the run used in the report: out_near_two_necklace.txt"""
import sys, math

def run(NN, drop):
    sys.argv = ["x", str(NN), "0", "1", "all"]
    src = open("two_necklace4.py").read()
    head = src.split("mode = sys.argv[4]")[0]
    ns = {}
    exec(head, ns)
    N = ns["N"]; lm = ns["lm"]; points = ns["points"]; D = ns["D"]; classify = ns["classify"]
    cyc = tuple((2 * k) % N for k in range(N))
    edges_full = [(cyc[k], cyc[(k + 1) % N]) for k in range(N)]
    edges = edges_full[:N - drop]
    pert = [0.05, -0.03, 0.02][:drop]
    fixed = [2 * math.pi * (i + 1) / N + pert[i] for i in range(drop)]
    def residual(x, edges):
        g = [0.0] + fixed + list(x)
        pts = points(g)
        if pts is None: return None
        vals = [D(pts[a], pts[b]) for a, b in edges]
        mean = sum(vals) / len(vals)
        return [v - mean for v in vals[:-1]], g, pts, mean
    ns["residual"] = residual
    x0 = [2 * math.pi * i / N for i in range(drop + 1, N)]
    x, cost = lm(x0, edges, iters=600)
    _, g, pts, mean = residual(x, edges)
    vals = sorted(D(pts[i], pts[j]) for i in range(N) for j in range(i + 1, N))
    classes = []; cur = 1
    for a, b in zip(vals, vals[1:]):
        if abs(a - b) < 1e-9 * (1 + abs(a)): cur += 1
        else: classes.append(cur); cur = 1
    classes.append(cur)
    E = sum(c * c for c in classes)
    print("N=%d drop=%d LM cost=%.2e type=%s E=%d E/N^2=%.3f largest classes=%s" % (
        N, drop, cost, classify(pts, tol=1e-7), E, E / N ** 2, sorted(classes, reverse=True)[:4]))

if __name__ == "__main__":
    for drop in (1, 2):
        for NN in (7, 9, 11, 13):
            run(NN, drop)
