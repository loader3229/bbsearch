# https://wiki.googology.top/index.php/PSS_Hydra

def copy_pss_hydra_bho(a, b):
    c=[]
    d=a[-1]
    for i in range(len(a)-1):
        c.append(a[i])
    while len(c) > 0:
        if d==0:
            a=c
            c=[]
            d=a[-1]
            for i in range(len(a)-1):
                c.append(a[i])
        elif d==1:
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
            if f<0:
                a=c
                c=[]
                d=a[-1]
                for i in range(len(a)-1):
                    c.append(a[i])
        elif d==2:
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
            if f<0:
                assert False
        else:
            assert False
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
    # if a != "init":
    #     print(a,c(a,b))
    global SIM_ERROR
    SIM_ERROR = ""
    state = "B"
    head = b+1
    tm_tape = generate_source_tm_tape(a, b)
    target_tm_tape = generate_target_tm_tape(c(a, b), b)
    
    for i in range(10):
        tm_tape.append(0)
    while(len(tm_tape) < len(target_tm_tape) + 10):
        tm_tape.append(0)

    while(len(target_tm_tape) < len(tm_tape)):
        target_tm_tape.append(0)
    
    # simulate tm

    rows = parse_tm_rows(tm)
    nsym = len(rows[0]) // 3

    first = True
    while (state != "B" or head != b+1 or first):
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

    if state == "B":
        if head<0 or head>=len(tm_tape):
            SIM_ERROR = "head out of range: %d" % head
            return False
        sym = tm_tape[head]
        if sym < 0 or sym >= nsym:
            SIM_ERROR = "bad symbol %r on the tape" % sym
            return False
        cell = tm_cell(rows, state, sym)
        nxt = cell[2]
        if nxt == 'Z':
            SIM_ERROR = "halted"
            return False
    
    for i in range(len(tm_tape)):
        if target_tm_tape[i] == 3:
            if tm_tape[i] != 3 and tm_tape[i] != 4:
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
    FBHO_9 = "---1LA---6RF1LF2LA3LA5RF3LG_6RC1RB---0LH1RZ4LK0LH------_0LB0LG5RC6RC6RC2LC8RD2LA4LA_0LH3LA5RD6RD0LE------------_---1RI2LE---4LA2LE3LE---4LA_1RB4RE7RI3RJ------1RJ------_1LA---5RG6RG4RC2LC1LG2LC---_---4RB------4RK2LH3LH---8RK_2LA1RI5RI6RI3RG------------_3LA1RJ5RJ6RJ0LC------------_0LG4LF7RK3LG0LK1RK3LG------"

    for i in range(1,10):
        assert simulate_tm(FBHO_9, [0], i, copy_pss_hydra_bho) == False
        assert SIM_ERROR == "halted"
    print("halt test passed")

    st = [0]
    while len(st) > 0:
        while len(st) > 11:
            st.pop()
            st[-1] += 1
        while len(st) > 0 and st[-1] > 2:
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
                if len(copy_pss_hydra_bho(st, i)) > 0:
                    assert simulate_tm(FBHO_9, st, i, copy_pss_hydra_bho)
                else:
                    assert simulate_tm(FBHO_9, st, i, copy_pss_hydra_bho) == False
                    assert SIM_ERROR == "halted"
            st.append(0)
        else:
            st[-1] += 1
        while len(st) > 0 and st[-1] > 2:
            st.pop()
            if len(st) == 0:
                print("hydra test passed")
                break
            st[-1] += 1

    print("all test passed")