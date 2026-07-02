#!/usr/bin/env python
"""Customizing CMA model parameters.

Shows three ways to pass parameters to CMASleepWakeModel:
1) Constructor kwargs
2) The update() method
3) A CMAModelParams object
"""

import numpy as np
from pfun_cma_model import CMASleepWakeModel, CMAModelParams


def constructor_kwargs():
    model = CMASleepWakeModel(
        N=48,
        d=2.0,
        taup=1.5,
        taug=[1.0, 2.0, 0.8],
        B=0.1,
        toff=0.5,
        seed=42,
    )
    return model


def update_method(existing_model):
    model = CMASleepWakeModel(N=24)
    model.update(
        d=2.0,
        taup=1.5,
        taug=[1.0, 2.0, 0.8],
        B=0.1,
        toff=0.5,
        seed=42,
    )
    return model


def params_object():
    params = CMAModelParams(
        N=48,
        d=2.0,
        taup=1.5,
        B=0.1,
        toff=0.5,
        seed=42,
    )
    model = CMASleepWakeModel(config=params)
    return model


if __name__ == "__main__":
    m1 = constructor_kwargs()
    m2 = update_method(m1)
    m3 = params_object()
    for i, m in enumerate([m1, m2, m3], 1):
        df = m.run()
        print(f"\nModel {i} — N={m.N}, d={m.d}, taup={m.taup}, B={m.B}, toff={m.toff}")
        print(df.to_string())
