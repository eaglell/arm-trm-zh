##### ​J1.2.570 ELR_EL

##### J1.2.570 ELR_EL

<div>

    // ELR_EL - accessor
    // =================
    accessor ELR_EL(el : bits(2)) <=> value : bits(64)
    begin
        getter
            var r : bits(64);
            case el of
                when EL1  => r = ELR_EL1();
                when EL2  => r = ELR_EL2();
                when EL3  => r = ELR_EL3();
                otherwise => unreachable;
            end;
            return r;
        end;
        setter
            let r : bits(64) = value;
            case el of
                when EL1  => ELR_EL1() = r;
                when EL2  => ELR_EL2() = r;
                when EL3  => ELR_EL3() = r;
                otherwise => unreachable;
            end;
        end;
    end;

</div>
