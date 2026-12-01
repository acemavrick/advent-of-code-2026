#include "../aoc.hpp"

int main() {
    unordered_map<int,int> fmap;
    int curr;
    while (cin >> curr) fmap[curr]++;
    vector<pair<int,int>> keys;
    for (pair<const int,int>& entry : fmap) {
        keys.push_back({entry.second, entry.first});
    }
    sort(keys.begin(), keys.end(), greater<>());
    long long prod = 1LL;
    for (int i = 0; i < 3; i++) {
        cout << keys[i].second << "," << keys[i].first << endl;
        prod *= keys[i].second;
    }
    cout << prod << endl;
    return 0;
}