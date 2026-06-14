"""Tiny Bayesian Network for Rain, Sprinkler, WetGrass."""

P_RAIN = 0.2
P_SPRINKLER = {
    True: 0.01,
    False: 0.4,
}
P_WET_GRASS = {
    (True, True): 0.99,
    (True, False): 0.8,
    (False, True): 0.9,
    (False, False): 0.0,
}


def joint_probability(rain, sprinkler, wet_grass):
    p_rain = P_RAIN if rain else 1 - P_RAIN
    p_sprinkler = P_SPRINKLER[rain] if sprinkler else 1 - P_SPRINKLER[rain]
    p_wet = P_WET_GRASS[(rain, sprinkler)] if wet_grass else 1 - P_WET_GRASS[(rain, sprinkler)]
    return p_rain * p_sprinkler * p_wet


def probability_rain_given_wet_grass():
    numerator = 0.0
    denominator = 0.0
    for rain in [True, False]:
        for sprinkler in [True, False]:
            probability = joint_probability(rain, sprinkler, True)
            denominator += probability
            if rain:
                numerator += probability
    return numerator / denominator


if __name__ == "__main__":
    print("P(Rain | WetGrass):", round(probability_rain_given_wet_grass(), 4))
