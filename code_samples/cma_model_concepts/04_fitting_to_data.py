#!/usr/bin/env python
"""Fitting the CMA model to glucose data.

Demonstrates loading sample data, formatting it for the model,
and fitting model parameters using scipy-based curve fitting.
"""

from pfun_cma_model import (
    read_sample_data,
    format_data,
    fit_model,
    CMAPlotConfig,
)


def load_and_prepare_data():
    df = read_sample_data(convert2json=False)
    print(f"Raw records: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    formatted = format_data(df, N=1024)
    return formatted


def fit_and_show_results(data):
    result = fit_model(
        data,
        tcol="t",
        ycol="G",
        tM=None,
        max_nfev=200000,
        method="L-BFGS-B",
    )
    print(f"Fit status:  ier={result.ier},  mesg={result.mesg}")
    print(f"Cond (cov):  {result.cond:.2f}")
    print(f"\nFitted parameters (popt_named):")
    for k, v in result.popt_named.items():
        print(f"  {k:<6} = {v:.6f}")
    return result


if __name__ == "__main__":
    data = load_and_prepare_data()
    result = fit_and_show_results(data)
