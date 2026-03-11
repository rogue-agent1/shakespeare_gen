#!/usr/bin/env python3
"""Shakespearean insult & sonnet generator — zero deps."""
import random
ADJ1=["artless","bawdy","churlish","dankish","errant","fawning","goatish","impertinent","jarring","loggerheaded"]
ADJ2=["base-court","beef-witted","clay-brained","dizzy-eyed","elf-skinned","fool-born","guts-griping","hedge-born","ill-breeding","knotty-pated"]
NOUNS=["apple-john","baggage","clotpole","dewberry","flap-dragon","gudgeon","haggard","horn-beast","lewdster","maggot-pie"]

def insult(seed=None):
    if seed is not None:random.seed(seed)
    return f"Thou {random.choice(ADJ1)}, {random.choice(ADJ2)} {random.choice(NOUNS)}!"

SONNETS=["Shall I compare thee to a summer's day?\nThou art more lovely and more temperate.",
"My mistress' eyes are nothing like the sun;\nCoral is far more red than her lips' red.",
"Let me not to the marriage of true minds\nAdmit impediments. Love is not love"]

def random_sonnet(seed=None):
    if seed is not None:random.seed(seed)
    return random.choice(SONNETS)

def test():
    i=insult(42)
    assert "Thou" in i and "!" in i
    s=random_sonnet(42)
    assert len(s)>20
    for _ in range(5):print(insult())
    print(f"\n{random_sonnet()}")
    print("\nAll tests passed!")
if __name__=="__main__":test()
