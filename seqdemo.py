import timeit
import time

import numpy as np

import sequences as seq


def main():

    print("-----------------")
    print("| codedrome.com |")
    print("| Sequences     |")
    print("-----------------\n")
    
    arithmetic()

    # geometric()

    # arithmetic_timing()

    # geometric_timing()


def arithmetic():

    np.set_printoptions(formatter={'float':lambda x: f"{x:0,.1f}"})

    arithseq = seq.arithmetic_ntr(first_value=3.0, count=24, com_diff=3.0)
    print(arithseq)

    print()

    arithseq = seq.arithmetic_ttotr(first_value=3.0, count=24, com_diff=3.0)
    print(arithseq)


def geometric():

    np.set_printoptions(formatter={'float':lambda x: f"{x:0,.4f}"})

    geomseq = seq.geometric_ntr(first_value=10.0, count=24, com_ratio=1.1)
    print(geomseq)

    print()

    geomseq = seq.geometric_ttotr(first_value=10.0, count=24, com_ratio=1.1)
    print(geomseq)


def arithmetic_timing():

    np.set_printoptions(formatter={'float':lambda x: f"{x:0,.1f}"})

    start = time.perf_counter_ns()
    arithseq = seq.arithmetic_ntr(first_value=3.0, count=10000, com_diff=1.1)
    end = time.perf_counter_ns()
    print(f"n-th term rule {end - start:0,} nanoseconds")

    start = time.perf_counter_ns()
    arithseq = seq.arithmetic_ttotr(first_value=3.0, count=10000, com_diff=1.1)
    end = time.perf_counter_ns()
    print(f"term to term rule {end - start:0,} nanoseconds")


def geometric_timing():

    np.set_printoptions(formatter={'float':lambda x: f"{x:0,.1f}"})

    start = time.perf_counter_ns()
    geomseq = seq.geometric_ntr(first_value=10.0, count=10000, com_ratio=1.001)
    end = time.perf_counter_ns()
    print(f"n-th term rule {end - start:0,} nanoseconds")

    start = time.perf_counter_ns()
    geomseq = seq.geometric_ttotr(first_value=10.0, count=10000, com_ratio=1.001)
    end = time.perf_counter_ns()
    print(f"term to term rule {end - start:0,} nanoseconds")


if __name__ == "__main__":

    main()
