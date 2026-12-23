"""The 9:30 Club on V Street."""
from art import metal, brick, warm, lit
from architecture import mechanical

PLACE = dict(
    name='9:30 Club',
    at=[-77.02363798, 38.91798833],
    angle=0,
    group='theater',
    order=92,
    detail=62,
    replace=[[0.01, 0.86, 4, 4]],
    view=[0.05, -0.47, 5.85, 19.524, 51, 37],
)


wall = brick("b39683")
coal = metal("39393c")
blue = "335377"
dark = brick("574644")
roof = "868380"


def build(m):
    # The door vestibule projects onto V Street near the 9th Street corner.
    main = [(-14.94,-10.16),(15.08,-10.16),(15.08,12.67),(-14.46,12.67)]
    m.prism(main,-3.58,11.07,wall,roof)
    for i,w in enumerate(m.walls(main)):
        c = w.length/2
        w.box(c,-3.11,w.length,.18,6.45,dark,.054)
        w.box(c,10.76,w.length+.58,.54,.71,coal,.14)
        if i in (0,3):
            for j in range(5):
                s = (j+.5)*w.length/5
                w.box(s,3.17,.48,.31,7.56,wall,.13)
                if m.detail:
                    w.panel(s,9.23,.77,.42,"554542",.41)
            if i==3:
                w.panel(6.14,.84,2.79,2.51,coal,.17)
            for j in range(3):
                s = (10.45 if i==3 else 10.23)+j*3.12
                w.box(s,1.06,2.94,.24,2.05,blue,.18)
                w.box(s,3.15,3.11,.56,.21,coal,.27)
                m.light(*w.xy(s,1.27),3.34,3.26,"e79857")
    front,_,back,_ = m.walls(main)
    m.box(-11.24,-11.4,-2.66,7.52,2.92,7.18,coal)
    m.box(-11.24,-12.03,4.52,8.01,3.81,.47,coal)
    m.box(-11.24,-13.96,4.56,7.81,.12,.13,lit("fbc379"))
    door = m.wall((-14.98,-12.86),(-7.49,-12.86))
    for u in (1.96,3.74,5.52):
        door.panel(u,.82,1.56,3.26,warm("433e3d"),.09)
        door.panel(u,.82,.067,3.19,"978b73",.17)
        m.light(*door.xy(u,.9),3.89,3.47,"fff1ad",True)
    front.box(24.86,-2.42,4.17,.44,5.98,coal,.18)
    front.panel(24.86,-.43,3.97,3.84,"675e55",.44)
    back.panel(4.41,-1.48,5.13,4.57,coal)
    m.box(4.11,2.71,11.08,16.34,13.44,1.28,"746965",top="827974")
    mechanical(m,-8.14,.49,11.08,6.12,10.72,2.46,"7f7d78",vents=3)
    if m.detail:
        m.box(4.64,4.77,12.37,5.16,3.31,.34,"584f4b")
        for k in range(3):
            m.column(3.16+1.51*k,4.77,12.71,.56,.91,coal,8)
