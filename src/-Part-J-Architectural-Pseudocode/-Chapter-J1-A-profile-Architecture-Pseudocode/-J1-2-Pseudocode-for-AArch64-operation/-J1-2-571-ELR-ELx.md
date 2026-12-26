##### ​J1.2.571 ELR_ELx

##### J1.2.571 ELR_ELx

<div>

    // ELR_ELx - accessor
    // ==================
    accessor ELR_ELx() <=> value : bits(64)
    begin
        getter
            assert PSTATE.EL != EL0;
            return ELR_EL(PSTATE.EL);
        end;
        setter
            assert PSTATE.EL != EL0;
            ELR_EL(PSTATE.EL) = value;
        end;
    end;

</div>
