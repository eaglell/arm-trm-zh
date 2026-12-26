##### ​J1.2.583 VBAR_EL

##### J1.2.583 VBAR_EL

<div>

    // VBAR_EL - accessor
    // ==================
    accessor VBAR_EL(regime : bits(2)) <=> value : bits(64)
    begin
        getter
            var r : bits(64);
            case regime of
                when EL1  => r = VBAR_EL1();
                when EL2  => r = VBAR_EL2();
                when EL3  => r = VBAR_EL3();
                otherwise => unreachable;
            end;
            return r;
        end;
        setter
            pass;
        end;
    end;

</div>
