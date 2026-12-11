// Problem: Next Prime (bf3)
// Problem URL: https://dmoj.ca/problem/bf3
// Submission: 4773416 (https://dmoj.ca/submission/4773416)
// Language: C++20 (CPP20)
// Submitted: August 15, 2022 at 08:28:44 PM UTC

#include <iostream>
#include <cmath>
using namespace std;

int isPrime(int num)
{
    if (num == 1) {
        return false;
    }
    if (num == 2) {
        return true;
    }
    if (num % 2 == 0) {
        return false;
    }
    for (int i = 3; i < sqrt(num) + 1; i += 2) {
        if (num % i == 0) {
            return false;
        }
    }
    return true;
}

int main()
{
    int num;
    cin >> num;

    int counter = 0;
    while (true) {
        if (isPrime(num + counter) == true) {
            break;
        }
        counter += 1;
    }
    cout << counter + num;
    return 0;
}