# https://wiki.googology.top/index.php/PSS_Hydra

def copy_pss_hydra(a, b):
    c=[]
    d=a[-1]
    for i in range(len(a)-1):
        c.append(a[i])
    while d==0:
        if len(c)==0:
            return c
        d=c[-1]
        c.pop()
    if d==1:
        c.append(0)
        e=0
        f=len(c)-1
        g=len(c)
        while f>=0:
            if c[f]==0:
                e=e+1
            else:
                e=e-1
            if e==0:
                for i in range(b):
                    for j in range(f,g):
                        c.append(c[j])
                return c
            f=f-1
        return c
    if d>=2:
        e=0
        f=len(c)-1
        g=len(c)
        while f>=0:
            if c[f]==0:
                e=e+1
            else:
                e=e-1
            if e<0:
              if c[f]<d:
                for i in range(b):
                    for j in range(f,g):
                        c.append(c[j])
                return c
              else:
                e=0
            f=f-1
        return c
    return c

def generate_source_tm_tape(a, b):
    c=[0]
    for i in range(b):
        c.append(1)
    c.append(1)
    for i in a:
        c.append(3)
        for j in range(i):
            c.append(2)
    return c

def generate_target_tm_tape(a, b):
    c=[1]
    for i in range(b):
        c.append(1)
    c.append(1)
    for i in a:
        c.append(3)
        for j in range(i):
            c.append(2)
    return c

def generate_init_tm_tape(b):
    c=[0]
    for i in range(b):
        c.append(1)
    c.append(1)
    c.append(6)
    c.append(2)
    return c

# ---- turing machine simulation --------------------------------------------
# A core row string holds one row per state, separated by '_'; the rows are
# in state order A, B, C, ...  Every row has 3 * nsym characters, one cell per
# symbol: <write symbol><move L|R><next state A..Y>.  '---' is a FREE cell
# (the core does not determine it) and a next state of 'Z' means "write, move,
# then halt".

# the reason for the last False returned by simulate_tm (for diagnostics)
SIM_ERROR = ""

def parse_tm_rows(tm):
    return tm.split('_')

def tm_cell(tm_rows, state, sym):
    """The transition cell of `state` on symbol `sym`, or None."""
    idx = ord(state) - ord('A')
    if idx < 0 or idx >= len(tm_rows):
        return None
    row = tm_rows[idx]
    if 3*sym + 3 > len(row):
        return None
    return row[3*sym:3*sym+3]

def simulate_tm(tm, a, b, c):
    global SIM_ERROR
    SIM_ERROR = ""
    state = "C"
    head = b+1
    if a == "init":
        tm_tape = generate_init_tm_tape(b)
        z=[]
        for i in range(1,b+3):
            z.append(i)
        target_tm_tape = generate_target_tm_tape(z, b)
        state = "N"
    else:
        tm_tape = generate_source_tm_tape(a, b)
        target_tm_tape = generate_target_tm_tape(c(a, b), b)
    

    while(len(tm_tape) < len(target_tm_tape) + 10):
        tm_tape.append(0)

    while(len(target_tm_tape) < len(tm_tape)):
        target_tm_tape.append(0)
    
    # simulate tm

    rows = parse_tm_rows(tm)
    nsym = len(rows[0]) // 3

    first = True
    while (state != "C" or head != b+1 or first):
        if head<0 or head>=len(tm_tape):
            SIM_ERROR = "head out of range: %d" % head
            return False
        sym = tm_tape[head]
        if sym < 0 or sym >= nsym:
            SIM_ERROR = "bad symbol %r on the tape" % sym
            return False
        cell = tm_cell(rows, state, sym)
        if cell is None:
            SIM_ERROR = "no row for state %r" % state
            return False
        if cell == '---':
            SIM_ERROR = "free cell: state %r on symbol %d" % (state, sym)
            return False
        w = int(cell[0])
        mv = cell[1]
        nxt = cell[2]
        tm_tape[head] = w
        if mv == 'R':
            head += 1
        elif mv == 'L':
            head -= 1
        else:
            SIM_ERROR = "bad move %r" % mv
            return False
        if nxt == 'Z':
            SIM_ERROR = "halted"
            return False
        state = nxt
        first = False

    for i in range(len(tm_tape)):
        if target_tm_tape[i] == 3:
            if tm_tape[i] != 3 and tm_tape[i] != 4 and tm_tape[i] != 6:
                return False
        elif tm_tape[i] != target_tm_tape[i]:
            return False
    return True

def validate_pss_hydra(a):
    st = []
    for i in a:
        if len(st) == 0:
            if i == 1:
                st.append(i)
            else:
                return False
        else:
            if i == 0:
                st.pop()
            elif i > st[-1]+1:
                return False
            else:
                st.append(i)
    return True

if __name__ == '__main__':
    FBO_8 = "0LH1RA---3LE---5RA---0LQ_---1RB1RT3LC------------_0LD4RC7RC3RC3RC---3RC---_---------0LD1RZ------0LA_---------4RG1LL------2LF_---------4RR---------2LF_1LP1RG7RG3RG---5RG------_---0LP---3LH4RB5LH---2LH_2LJ---7RI3RI4RI---6RI---_3RN7RN---3LJ4LJ---6LJ2LJ_3LJ---7RK3RK4RK---------_1RB1LL---3LL1LN------2LL_4LJ1RM7RM3RM0RM---0RO---_1RB4RM1RI0RK4LL---6LL---_6RI2LO7RO3LO3LE---5LO2LO_---1LP---3LP3LE5LP---2LP_---------5LE---------5LQ_0LU1RA7RR3RR---5RA0RR---_------1RT3RR------0RR---_0LO---7RT3RT---6LU6RT---_0LU7RS---3LU4LL---6LU2LU"
    # test init
    for i in range(1,10):
        assert simulate_tm(FBO_8, "init", i, copy_pss_hydra)
    print("init test passed")

    for i in range(1,10):
        assert simulate_tm(FBO_8, [0], i, copy_pss_hydra) == False
        assert SIM_ERROR == "halted"
    print("halt test passed")

    st = [0]
    while len(st) > 0:
        while len(st) > 9:
            st.pop()
            st[-1] += 1
        while len(st) > 0 and st[-1] > len(st):
            st.pop()
            if len(st) == 0:
                break
            st[-1] += 1
        if len(st) == 0:
            print("hydra test passed")
            break
        if validate_pss_hydra(st):
            for i in range(1,5):
                # print(st)
                assert simulate_tm(FBO_8, st, i, copy_pss_hydra)
            st.append(0)
        else:
            st[-1] += 1
        while len(st) > 0 and st[-1] > len(st):
            st.pop()
            if len(st) == 0:
                print("hydra test passed")
                break
            st[-1] += 1

    print("all test passed")