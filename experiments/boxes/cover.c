/* Greedy coverings for multifractal analysis. gcc -O3 -march=native -shared -fPIC -o cover.so cover.c -lm
   dist: n*n int16 hop distances. sizes: box sizes of one covering; returns the number of boxes. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

/* Centres in the given order; a covered node is skipped (BCFS, BCC). */
int cover(const int16_t *dist, int n, const int32_t *order, int r, int32_t *sizes) {
    uint8_t *c = calloc(n, 1);
    int left = n, k = 0;
    for (int i = 0; i < n && left; i++) {
        int s = order[i];
        if (c[s]) continue;
        const int16_t *d = dist + (size_t)s * n;
        int m = 0;
        for (int j = 0; j < n; j++) { uint8_t in = (d[j] <= r) & !c[j]; m += in; c[j] |= in; }
        sizes[k++] = m; left -= m;
    }
    free(c);
    return k;
}

/* Greedy set cover: the ball with most uncovered nodes, ties by priority.
   This is the choice of centres in MEMB (Song et al. 2007). */
int memb(const int16_t *dist, int n, const int32_t *prio, int r, int32_t *sizes) {
    uint8_t *c = calloc(n, 1);
    int32_t *mass = calloc(n, sizeof *mass);
    int left = n, k = 0;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) mass[i] += dist[(size_t)i * n + j] <= r;
    while (left) {
        int b = 0;
        for (int i = 1; i < n; i++) if (mass[i] > mass[b] || (mass[i] == mass[b] && prio[i] > prio[b])) b = i;
        const int16_t *d = dist + (size_t)b * n;
        int m = 0;
        for (int j = 0; j < n; j++) if (d[j] <= r && !c[j]) {
            c[j] = 1; m++;
            const int16_t *e = dist + (size_t)j * n;
            for (int i = 0; i < n; i++) mass[i] -= e[i] <= r;
        }
        sizes[k++] = m; left -= m;
    }
    free(c); free(mass);
    return k;
}

/* MCWR (Liao et al. 2019): each centre is the node of largest excluded mass with
   probability p, else any node at random; a centre that covers nothing is dropped.
   Ties by priority. */
static uint64_t next(uint64_t *s) { *s ^= *s << 13; *s ^= *s >> 7; *s ^= *s << 17; return *s; }
int mcwr(const int16_t *dist, int n, const int32_t *prio, int r, double p, uint64_t seed, int32_t *sizes) {
    uint8_t *c = calloc(n, 1);
    int32_t *mass = calloc(n, sizeof *mass);
    int left = n, k = 0;
    if (p > 0) for (int i = 0; i < n; i++) { const int16_t *d = dist + (size_t)i * n; int m = 0; for (int j = 0; j < n; j++) m += d[j] <= r; mass[i] = m; }
    while (left) {
        int b = 0;
        if ((next(&seed) >> 11) * 0x1.0p-53 < p) {
            for (int i = 1; i < n; i++) if (mass[i] > mass[b] || (mass[i] == mass[b] && prio[i] > prio[b])) b = i;
        } else b = next(&seed) % n;
        const int16_t *d = dist + (size_t)b * n;
        int m = 0;
        for (int j = 0; j < n; j++) if (d[j] <= r && !c[j]) {
            c[j] = 1; m++;
            if (p > 0) { const int16_t *e = dist + (size_t)j * n; for (int i = 0; i < n; i++) mass[i] -= e[i] <= r; }
        }
        if (m) sizes[k++] = m;
        left -= m;
    }
    free(c); free(mass);
    return k;
}
