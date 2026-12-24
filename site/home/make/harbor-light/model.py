from art import ceramic, lit, masonry, metal

PLACE = dict(name="Harbor Light", at=[-74.0139, 40.7409],
             view=[0, 0, 19, 19.2, 73, 62])

def build(m):
    # Pier
    m.column(0, 0, 0, 13, 3, masonry("b9b3a8"), 8)

    # Tower
    for i in range(5):
        color = "e8513a" if i % 2 == 0 else "f7f3ea"
        m.column(0, 0, 3 + i*5, 5.4 - i*.5, 5,
                 ceramic(color), 28, upper=4.9 - i*.5)

    # Lantern
    m.column(0, 0, 28, 4.6, .6, metal("35405b"), 28)
    m.column(0, 0, 28.6, 2.3, 4, lit("ffcf79"), 12)
    m.dome(0, 0, 32.6, 3, 2.4, metal("35405b"))

    # Light
    m.light(0, 0, 30.6, 110, "ffbf84", True)
