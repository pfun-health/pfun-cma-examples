#!/usr/bin/env python
"""Basic model creation and running.

Creates a CMASleepWakeModel with default parameters,
runs the simulation, and inspects the output DataFrame.
"""

from pfun_cma_model import CMASleepWakeModel


def run_basic_model():
    model = CMASleepWakeModel(N=24)
    df = model.run()
    print(df.to_string())
    return model, df


if __name__ == "__main__":
    model, df = run_basic_model()
