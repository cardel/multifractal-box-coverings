/* Box covering by colouring: every pair in a box is at distance < l. gcc -O3 -march=native -shared -fPIC -o color.so color.c -lm
   dist: n*n int16. box[i]: box of node i. Every function returns the number of boxes of the covering left in box. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static uint64_t next(uint64_t *s) { *s ^= *s << 13; *s ^= *s >> 7; *s ^= *s << 17; return *s; }
static double unif(uint64_t *s) { return (next(s) >> 11) * 0x1.0p-53; }

/* Boxes as linked lists: head[b], nxt[i], prv[i], size[b]. */
typedef struct { int *head, *nxt, *prv, *size; } L;
static L make(int n) { L a = {malloc(4 * n), malloc(4 * n), malloc(4 * n), calloc(n, 4)}; for (int i = 0; i < n; i++) a.head[i] = -1; return a; }
static void drop(L a) { free(a.head); free(a.nxt); free(a.prv); free(a.size); }
static void add(L a, int i, int b) { a.nxt[i] = a.head[b]; a.prv[i] = -1; if (a.head[b] >= 0) a.prv[a.head[b]] = i; a.head[b] = i; a.size[b]++; }
static void del(L a, int i, int b) { if (a.prv[i] >= 0) a.nxt[a.prv[i]] = a.nxt[i]; else a.head[b] = a.nxt[i]; if (a.nxt[i] >= 0) a.prv[a.nxt[i]] = a.prv[i]; a.size[b]--; }
static int fits(L a, const int16_t *d, int b, int l) { for (int j = a.head[b]; j >= 0; j = a.nxt[j]) if (d[j] >= l) return 0; return 1; }

/* Greedy colouring in the given order; the box is drawn among the feasible ones (Kuang et al. 2014, Algorithm 1). */
int greedy(const int16_t *dist, int n, const int32_t *order, int l, uint64_t seed, int32_t *box) {
    L a = make(n); int k = 0;
    for (int t = 0; t < n; t++) {
        int i = order[t], c = -1, m = 0; const int16_t *d = dist + (size_t)i * n;
        for (int b = 0; b < k; b++) if (fits(a, d, b, l) && next(&seed) % ++m == 0) c = b;
        if (c < 0) c = k++;
        box[i] = c; add(a, i, c);
    }
    drop(a); return k;
}

/* One generation of one particle (Kuang et al. 2015, Eqs. 3 to 8). adj/ptr: neighbours. x, v, p (personal best), g (global best). */
int pso_step(const int16_t *dist, int n, const int32_t *ptr, const int32_t *adj, int l, uint64_t *seed, int32_t *x, int8_t *v, const int32_t *p, const int32_t *g) {
    L a = make(n); int k = 0; int *c = malloc(4 * n);
    double w = unif(seed), r1 = 1.494 * unif(seed), r2 = 1.494 * unif(seed);
    for (int i = 0; i < n; i++) v[i] = unif(seed) < 1 / (1 + exp(-(w * v[i] + r1 * (p[i] != x[i]) + r2 * (g[i] != x[i]))));
    for (int i = 0; i < n; i++) add(a, i, x[i]);
    for (int i = 0; i < n; i++) if (v[i]) {
        int m = 0; const int16_t *d = dist + (size_t)i * n;
        for (int e = ptr[i]; e < ptr[i + 1]; e++) c[m++] = x[adj[e]];
        while (m) {
            int j = next(seed) % m, b = c[j]; c[j] = c[--m];
            if (b != x[i] && fits(a, d, b, l)) { del(a, i, x[i]); add(a, i, b); x[i] = b; break; }
        }
    }
    for (int b = 0; b < n; b++) k += a.size[b] > 0;
    free(c); drop(a); return k;
}

/* Max-min ant colony (Li et al. 2017): heuristic |C_k|, alpha = beta = 1, P = 0.5, rho = 0.1; the best ant of each iteration deposits. */
int aco(const int16_t *dist, int n, const int32_t *order, int l, int ants, int iters, uint64_t seed, int32_t *best) {
    size_t nn = (size_t)n * n; float *tau = malloc(nn * sizeof *tau); double *w = malloc(n * sizeof *w);
    int32_t *cur = malloc(4 * n), *it = malloc(4 * n); int top = n; const double rho = .1, root = pow(.5, 1. / iters);
    for (size_t i = 0; i < nn; i++) tau[i] = 1;
    for (int t = 0; t < iters; t++) {
        double hi = 1 / ((1 - rho) * top), lo = hi * (1 - root) / ((iters / 2. - 1) * root); if (lo > hi) lo = hi;
        for (size_t i = 0; i < nn; i++) tau[i] = tau[i] > hi ? hi : tau[i] < lo ? lo : tau[i];
        int kb = n + 1;
        for (int s = 0; s < ants; s++) {
            L a = make(n); int k = 0;
            for (int o = 0; o < n; o++) {
                int i = order[o], c = -1; double tot = 0; const int16_t *d = dist + (size_t)i * n; const float *f = tau + (size_t)i * n;
                for (int b = 0; b < k; b++) {           /* tau_ik * |C_k| is the sum of tau over the box */
                    double u = 0; int j = a.head[b];
                    for (; j >= 0 && d[j] < l; j = a.nxt[j]) u += f[j];
                    if (j >= 0) continue;
                    tot += u; if (unif(&seed) * tot < u) c = b;
                }
                if (c < 0) c = k++;
                cur[i] = c; add(a, i, c);
            }
            drop(a);
            if (k < kb) { kb = k; memcpy(it, cur, 4 * n); }
        }
        if (kb < top) { top = kb; memcpy(best, it, 4 * n); }
        double dep = (1 + (double)top / n) * rho;
        for (int i = 0; i < n; i++) { float *f = tau + (size_t)i * n; for (int j = 0; j < n; j++) f[j] = (1 - rho) * f[j] + dep * (it[i] == it[j]); }
    }
    free(tau); free(w); free(cur); free(it); return top;
}
