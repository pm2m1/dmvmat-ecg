// Weighted Harrell concordance. No I/O, record identities, or outcome storage.
#include <vector>
#include <cmath>
extern "C" double phase8_concordance(
    int n, int nrank, const int* order, const int* group_end,
    const int* event, const int* rank, const int* lower, const int* upper,
    const double* weights) {
    std::vector<double> tree(nrank + 1, 0.0);
    auto add = [&](int index, double value) {
        for (int j=index+1; j<=nrank; j+=j&-j) tree[j]+=value;
    };
    auto prefix = [&](int count) {
        double value=0;
        for (int j=count; j>0; j-=j&-j) value+=tree[j];
        return value;
    };
    double numerator=0, denominator=0, total=0;
    for (int start=0; start<n;) {
        int end=group_end[start];
        // Event/censor ties are comparable; event/event ties are not.
        for (int k=start; k<end; ++k) {
            int i=order[k];
            if (!event[i]) {add(rank[i],weights[i]); total+=weights[i];}
        }
        for (int k=start; k<end; ++k) {
            int i=order[k];
            if (event[i] && weights[i]>0) {
                double lo=prefix(lower[i]), hi=prefix(upper[i]);
                numerator+=weights[i]*(lo+0.5*(hi-lo));
                denominator+=weights[i]*total;
            }
        }
        for (int k=start; k<end; ++k) {
            int i=order[k];
            if (event[i]) {add(rank[i],weights[i]); total+=weights[i];}
        }
        start=end;
    }
    return denominator>0 ? numerator/denominator : NAN;
}
