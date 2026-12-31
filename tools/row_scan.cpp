// SPDX-License-Identifier: EPL-2.0
// Exact raw-row classification over binary columns, after normalising rows whose
// coefficients are all -1: partitioning (sum = 1), packing (sum <= 1) and
// covering (sum >= 1). Empty rows are counted separately; all others are "other".
// Output: path rows cols nz partitioning packing covering empty other binary
//         general_integer sense negated_set_rows
#include "OsiClpSolverInterface.hpp"
#include <cstdio>
#include <cmath>
int main(int argc, char **argv) {
  for (int a = 1; a < argc; a++) {
    OsiClpSolverInterface si;
    si.messageHandler()->setLogLevel(0);
    si.getModelPtr()->setLogLevel(0);
    if (si.readMps(argv[a], "")) { printf("%s\tREADERR\n", argv[a]); continue; }
    const CoinPackedMatrix *m = si.getMatrixByRow();
    const int *len = m->getVectorLengths(); const CoinBigIndex *st = m->getVectorStarts();
    const double *el = m->getElements(); const int *ind = m->getIndices();
    int negated = 0, part = 0, pack = 0, cov = 0, empty = 0, other = 0, nbin = 0, nint = 0;
    for (int j = 0; j < si.getNumCols(); ++j) { if (si.isBinary(j)) nbin++; else if (si.isInteger(j)) nint++; }
    double inf = si.getInfinity();
    for (int i = 0; i < si.getNumRows(); ++i) {
      if (!len[i]) { empty++; continue; }
      double sign = el[st[i]] < 0.0 ? -1.0 : 1.0;
      bool unit = true;
      for (CoinBigIndex k = st[i]; k < st[i] + len[i]; ++k) unit = unit && sign * el[k] == 1.0 && si.isBinary(ind[k]);
      double lo = si.getRowLower()[i], up = si.getRowUpper()[i];
      if (sign < 0.0) {
        const double t = lo;
        lo = -up;
        up = -t;
      }
      if (unit && sign < 0.0) negated++;
      if (unit && lo == 1.0 && up == 1.0) part++;
      else if (unit && up == 1.0 && lo <= -inf) pack++;
      else if (unit && lo == 1.0 && up >= inf) cov++;
      else other++;
    }
    printf("%s\t%d\t%d\t%ld\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%d\n", argv[a], si.getNumRows(), si.getNumCols(), (long)si.getNumElements(),
           part, pack, cov, empty, other, nbin, nint, si.getObjSense() > 0 ? "min" : "max", negated);
    fflush(stdout);
  }
}
